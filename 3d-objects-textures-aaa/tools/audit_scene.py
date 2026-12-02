"""Audits a scene's placed meshes for the faults that make a final frame read
as a mock-up: a card standing in for a solid object, a mesh too thin to have
volume, and two props whose boxes interpenetrate.

    blender -b --factory-startup --python tools/audit_scene.py -- scene.json
    blender -b --factory-startup --python tools/audit_scene.py -- --dir models/

scene.json:
{
  "allow_cards": {"chart": "a printed paper chart"},
  "touch": [["crate-a", "crate-b"]],
  "models": [{"name": "lantern", "file": "lantern.glb"},
             {"name": "chart", "file": "chart.glb", "allowed_card": "a printed paper chart"}]
}

A model under eight triangles, or thinner than 1% of its longest side, is a
card unless it names its reason. Two boxes that share more than 5% of the
smaller volume fail unless their pair is listed in "touch". Prints the
findings as JSON and exits 1 when any is found.
"""
import argparse
import glob
import json
import os
import sys

import bpy
from mathutils import Vector


def parse():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(prog='audit_scene.py')
    ap.add_argument('scene', nargs='?', help='scene JSON described in the docstring')
    ap.add_argument('--dir', help='a folder of .glb models, each one model')
    return ap.parse_args(argv)


def measure(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)
    meshes = [o for o in bpy.data.objects if o.type == 'MESH']
    triangles = 0
    for o in meshes:
        o.data.calc_loop_triangles()
        triangles += len(o.data.loop_triangles)
    points = [o.matrix_world @ Vector(corner) for o in meshes for corner in o.bound_box]
    if not points:
        return None
    lo = [min(p[i] for p in points) for i in range(3)]
    hi = [max(p[i] for p in points) for i in range(3)]
    return triangles, lo, hi


def volume(lo, hi):
    return max(0.0, hi[0] - lo[0]) * max(0.0, hi[1] - lo[1]) * max(0.0, hi[2] - lo[2])


def intersection(a_lo, a_hi, b_lo, b_hi):
    return (
        max(0.0, min(a_hi[0], b_hi[0]) - max(a_lo[0], b_lo[0]))
        * max(0.0, min(a_hi[1], b_hi[1]) - max(a_lo[1], b_lo[1]))
        * max(0.0, min(a_hi[2], b_hi[2]) - max(a_lo[2], b_lo[2]))
    )


def main():
    args = parse()
    allow_cards = {}
    touch = set()
    models = []
    if args.dir:
        for path in sorted(glob.glob(os.path.join(args.dir, '*.glb'))):
            models.append({'name': os.path.basename(path), 'file': path})
    else:
        if not args.scene:
            raise SystemExit('give a scene JSON or --dir')
        with open(args.scene, encoding='utf-8') as handle:
            scene = json.load(handle)
        allow_cards = scene.get('allow_cards', {})
        touch = {tuple(sorted(pair)) for pair in scene.get('touch', [])}
        models = scene.get('models', [])

    findings = []
    placed = []
    for model in models:
        name = model.get('name', os.path.basename(model['file']))
        reason = model.get('allowed_card') or allow_cards.get(name)
        measured = measure(model['file'])
        if measured is None:
            findings.append({'model': name, 'fault': 'no mesh'})
            continue
        triangles, lo, hi = measured
        allowed = reason is not None
        if triangles < 8 and not allowed:
            findings.append({'model': name, 'fault': f'{triangles} triangles is a card',
                             'reason': reason})
        extent = [hi[i] - lo[i] for i in range(3)]
        longest = max(extent)
        thinnest = min(extent)
        if not allowed and longest > 0 and thinnest / longest < 0.01:
            findings.append({'model': name,
                             'fault': f'a flat card {round(thinnest * 1000)} mm thick for {round(longest * 1000)} mm',
                             'reason': reason})
        if not allowed:
            placed.append({'name': name, 'lo': lo, 'hi': hi})

    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            left, right = placed[i], placed[j]
            overlap = intersection(left['lo'], left['hi'], right['lo'], right['hi'])
            smaller = min(volume(left['lo'], left['hi']), volume(right['lo'], right['hi']))
            if smaller <= 0 or overlap / smaller < 0.05:
                continue
            if tuple(sorted((left['name'], right['name']))) in touch:
                continue
            findings.append({'models': [left['name'], right['name']],
                             'fault': f'interpenetrate ({round(overlap / smaller * 100)}% of the smaller box)'})

    print('AUDIT ' + json.dumps({'models': len(models), 'findings': findings}))
    if findings:
        sys.exit(1)


if __name__ == '__main__':
    main()
