"""Audits a scene's placed meshes for the faults that make a final frame read
as a mock-up: a card standing in for a solid object, a mesh too thin to have
volume, two props whose boxes interpenetrate, and a prop that floats above the
floor with nothing under it.

    blender -b --factory-startup --python tools/audit_scene.py -- scene.json
    blender -b --factory-startup --python tools/audit_scene.py -- --dir models/

scene.json:
{
  "allow_cards": {"chart": "a printed paper chart"},
  "touch": [["crate-a", "crate-b"]],
  "floor": 0.0,
  "allow_air": ["dinghy", "lamp-rig"],
  "models": [{"name": "lantern", "file": "lantern.glb", "at": [1.2, -2.0, 0.0]},
             {"name": "chart", "file": "chart.glb", "at": [4.0, 2.8, 1.8],
              "allowed_card": "a printed paper chart"}]
}

A model under eight triangles, or thinner than 1% of its longest side, is a
card unless it names its reason. Two boxes that share more than 5% of the
smaller volume fail unless their pair is listed in "touch". With "floor": a
model whose lowest point stands more than 3 cm above it fails unless another
placed box holds it up or its name is in "allow_air" (a suspended fixture, a
prop on a fit-out shelf). "at" is the model's placement in world metres;
without it the model is audited at the origin. Prints the findings as JSON
and exits 1 when any is found.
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
    floor = None
    allow_air = set()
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
        floor = scene.get('floor')
        allow_air = set(scene.get('allow_air', []))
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
        at = model.get('at', [0.0, 0.0, 0.0])
        lo = [lo[i] + at[i] for i in range(3)]
        hi = [hi[i] + at[i] for i in range(3)]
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

    if floor is not None:
        for entry in placed:
            if entry['name'] in allow_air:
                continue
            bottom = entry['lo'][2]
            if bottom <= floor + 0.03:
                continue
            held = False
            for other in placed:
                if other is entry:
                    continue
                if not (other['lo'][2] <= bottom + 0.03 and other['hi'][2] >= bottom - 0.25):
                    continue
                if (min(entry['hi'][0], other['hi'][0]) > max(entry['lo'][0], other['lo'][0])
                        and min(entry['hi'][1], other['hi'][1]) > max(entry['lo'][1], other['lo'][1])):
                    held = True
                    break
            if not held:
                findings.append({'model': entry['name'],
                                 'fault': f"floats {round((bottom - floor) * 1000)} mm above the floor"})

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
