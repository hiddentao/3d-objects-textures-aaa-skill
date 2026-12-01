---
name: 3d-objects-textures-aaa
description: Make AAA-quality 3D models and whole scenes from concept pictures. An image model makes the concept art and the reference views; Tripo3D makes the base mesh; Blender does the finish; the engine draws it. Covers the spec, the concept review before credits, AAA settings and every Blender refinement: size, facing, repairs, baking to a game mesh, procedural materials, LODs and export. For a whole scene it fixes the order: the concept sets the mood, the match target is painted from a render, light and materials come before any model, and the result is verified with numbers and a blind comparison. Realism is a lighting problem first: no ambient fill, pools from visible fixtures, a directional light map, contact occlusion, one regime per prop. Use for a 3D model, prop, character, building or environment from text, concept art or a photo; for Tripo3D setup (API key, keychain, tripo-cli, login, MCP server); when a model needs fixing, baking, LODs or export; or for tripo-mcp, Tripo Bridge, Tripo credits or Blender MCP.
license: MIT
metadata:
  repository: https://github.com/hiddentao/3d-objects-textures-aaa-skill
---

# Tripo3D models, finished in Blender

Tripo3D turns a picture or a prompt into a textured mesh in about a minute.
Each run costs credits, its controls are coarse, and a new model version gives
a different mesh for the same request. Blender is free and exact, and a script
gives the same result every time. So this skill spends its care on the
pictures before the run, takes the base mesh from Tripo3D once, keeps it, and
makes every refinement in Blender. Pay for a new run only when the shape is
wrong. Size, facing, a lumpy hand, a texture tint and a triangle budget are
all Blender fixes.

The path has seven steps: what the human does first, setup, the spec, the
concept art, the reference views, the run, and the Blender finish.

**A model, or a whole room, is not finished because it passed a review in
Blender.** A scene is finished when a frame from the target engine stands
beside its concept photo and matches it, measured. Materials and light are
settled before any model is built, every model is judged in the target light at
the output camera distance, and nothing is approved in a studio.
Every stage is built by one agent and judged by an adversarial reviewer agent
that did not build it, and a builder never passes its own work.
[pipeline](references/pipeline.md) gives the stages, the gates and the numbers.

**The concept pictures set the mood, never the geometry.** Generated views are
independent inventions: they move items, disagree with themselves and cannot be
made to agree by redrawing. The match target is a set of images painted from
renders of the real scene, one per camera, which agree by construction. Read the
pictures for palette, contents and composition; measure the scene for size.

**The concept is also the fidelity target.** A target painted from a render
inherits the render's emptiness, so a project that paints first and builds later
tunes itself to a flat standard. Measure the concept's object count, edge
density, luminance spread, warm-light share and material detail; build the scene
to those numbers; prove the render reaches them; only then paint the target, and
let the paint finish the picture rather than invent content. A concept that
carries ten times the objects and four times the warm lights of its render is
the common case, and no repaint adds them honestly. The budget and the parity
gate are in the pipeline reference's concept section
([pipeline](references/pipeline.md)).

**Confirm the measurable design with the author before building.** The
dimensions and the relative ones (the space from the focal object to every
wall), the doorway and window sizes, the object counts and places, the
material classes and the light plan are decisions, not measurements to assume.
Review them with the author as numbers and pictures, record the answers and
every accepted departure from the concept, and revisit them in the parity loop.
A wrong dimension means rebuilding the shell and rebaking its light.

**Every judged view carries an itemised inventory.** A count of objects is not
evidence: list every concept item as a row with its class, its place in the
picture, the asset id that draws it or the word missing, and its apparent size.
A row is present only when that id is actually placed and drawn from the judged
camera; a model in the library, a prop behind a screen or an item out of frame
counts as missing. The view passes only when no row is missing and every size
is within half to twice the concept's. Rebuild the table after every change.

**The comparison is a loop, run without being asked.** Draw every judged
camera, refresh the inventory and the measured numbers, fix the largest
player-facing gap (a missing item before a tone, a misplacement before a tint,
light before texture, geometry before post), and draw again until nothing
moves. A review that reports only a count or only mean brightness has not done
the comparison. A venue that stops at "close enough" once has not finished.
[pipeline](references/pipeline.md) has the loop and the inventory table.

**After each rebuild, remove what it replaced.** The asset library holds the
sources a build reads, the current output and the files the client ships. Delete
superseded levels, replaced maps, tuning backups and models no longer placed by
any scene, in the same change that replaces or drops them; keep the licence
notes. Obsolete assets are not free: they are downloaded, reviewed and shipped
by mistake.

**Realism is light first.** No ambient term carries the room; every pool has a
visible fixture; the light map stores a direction so normal-mapped relief
shades; every prop takes one light regime and is seated by contact occlusion;
surface detail and the grade come after. A fill-lit room cannot be rescued by
more polygons. [pipeline](references/pipeline.md#how-a-realistic-room-is-lit)
has the list and the failures it rules out.

**Realism is also material detail at every scale the camera resolves.** Set
texel density from the closest play distance (1,024 px/m is the published
starting figure), carry a second high-frequency detail normal for pits and
chipped edges with cavity in the joints, and mask in moisture, soot, dust,
lichen and wear so roughness varies. Measure colour from the target. Audit
before changing: density, normal tilt, detail contrast, colour, and audit the
file that ships rather than the source that was built; check the authored
normal scale and occlusion strength before rebuilding a map; know the engine's
texture ceiling and state the shipped density.
[pipeline](references/pipeline.md#what-makes-a-surface-read-as-real) has the
standard.

**A picture reads as lit by its edges.** Check points of brightness, points of
contact, the cast shadows' direction and softness, and the reflections, not
only the mean brightness; audit every shadow in the target against the render.
[pipeline](references/pipeline.md#light-is-read-by-its-edges-not-only-by-its-brightness)
has the list.

**Place by front-to-back order, not just position.** Work out what stands in
front of what from the pictures, list it per wall, place the relatives and check
the order in depth from every judged camera. A reviewer who did not place them
writes the order down and fails any item hidden by something that should be
behind it.
[pipeline](references/pipeline.md#front-to-back-order-and-relative-placement)
has the rules.

**Ship large assets in parts that load progressively.** The loading screen is
part of the experience: a bar that freezes for seconds reads as a hang. Keep a
small metadata file and put its payloads in separate binary files beside it,
never inside one multi-megabyte JSON and never base64, so each part is an item
the loader counts and the progress advances part by part. Measure the longest
silent gap on the start timeline, not only its total, and re-measure after
every asset change.

**A placed item's transform is checked, not assumed.** Record each item's
position, its yaw and pitch, its size and scale, what it stands on or hangs
from, and its gap to its nearest neighbours; then check from every judged
camera its apparent size, the angle at which its faces show, which way it
faces, its contact with its support and its alignment to the wall, floor or
furniture line. An item that exists but is turned, scaled or offset wrongly
counts as missing. A reviewer who did not place it re-derives each transform
from the concept and the plan and fails what the numbers cannot reproduce.

**Keep every item out of the zones other things own.** Player bays, camera
paths, the drop of a hanging fixture, door swings, fixture extents and judged
sight lines each belong to something else. Write a placement table with a
measured clearance per item to every reserved zone, assert it in a test over
the scene data, check the drawn result, and re-walk the whole list after any
rebuild or new prop.
[pipeline](references/pipeline.md#reserve-the-zones-something-else-owns) has
the zone list and the table.

**Get a material reference, not a concept.** A concept picture is design; a AAA
surface needs a reference of its own. Choose the route by measured detail: a
photoreal surface needs photographed height, albedo and roughness at the density
the camera resolves, so real scans come first for stone, slate, timber, floor,
metal, rope, cloth, leather and paint, and generated or procedural work supplies
unique forms and the wear and grime layers. Judge every route at play distance
in the scene's own light. Source from the free Megascans library on Fab (free
since November 2026, commercial use, any engine) and the CC0 Poly Haven and
ambientCG libraries; search Fab with its Free pricing filter and record the
licence each listing shows. When in doubt whether an item's material is good
enough, ask the owner. Derive the maps by recorded steps either way, record
which route each material took, and never enter the owner's credentials for a
download.
[pipeline](references/pipeline.md#get-a-material-reference-not-a-concept) has
the rules.

Tested on 2026-11-20 with `tripo-cli` 0.11.2, Blender 5.3.0 and Node 24 on
macOS. The path from concept to finished model was tested on 2026-11-27 on
Linux, with Blender 5.3.0, dry runs of `tripo-cli` 0.11.4, and one real H3.1
run through fal.ai. If `tripo --version` prints a newer version, trust
`tripo docs --topic commands/make` over this file for flags.

## Reference files

This file takes one model from setup to a finished GLB. Open a reference only
when the task needs its detail.

| Reference | Open it when you are | Lines |
| --- | --- | --- |
| [setup](references/setup.md) | installing or signing in, adding the MCP server, working on Linux, or tempted by another Tripo route | 156 |
| [concept](references/concept.md) | writing the spec, choosing a quality tier, or making and accepting concept art | 137 |
| [scenes](references/scenes.md) | making the items of a scene or environment, such as a furnished room, from one scene concept | 199 |
| [pictures](references/pictures.md) | making the reference views, preparing and measuring them, and having them reviewed | 376 |
| [generation](references/generation.md) | choosing a model or parameters, AAA settings, using several pictures, chaining Tripo's own steps, or counting credits | 226 |
| [blender](references/blender.md) | fixing a model, checking it against the views, baking a game mesh, handing it to a web engine, or working in a live Blender | 458 |
| [pipeline](references/pipeline.md) | building a scene or a room for a game, lighting it and detailing its materials so it reads as real, placing items clear of the zones others own, judging a finished scene against its concept pictures, or setting up the measurement harness | 828 |
| [errors](references/errors.md) | reading a failed command's exit code, or a script error | 51 |

The five scripts this file runs are in `tools/` beside it. Below,
`<skill-dir>` means the folder that holds this `SKILL.md`.

## 1. What a human must do first

An agent cannot do these. Ask for them before you run anything.

1. **A paid Tripo3D API account,** at <https://developers.tripo3d.ai>
   (international) or <https://developers.tripo3d.com> (China mainland). API
   credits are separate from Tripo Studio credits. Paid matters for rights:
   Tripo's terms give paid users the rights to their outputs, publishing and
   sale included (section 5.2.2), and keep free users' outputs for Tripo
   (section 5.2.1).
2. **The API key in the system's secret store.** On macOS the human runs this
   and types the key at the prompt, so the key never passes through chat:

   ```bash
   security add-generic-password -a "$USER" -s tripo3d-api-key -w
   ```

   Without a key, the browser sign-in in
   [setup](references/setup.md#signing-in-without-a-key) works too.
3. **Blender 5.x,** with `blender` on the path. Live control also needs the
   Blender Lab MCP add-on with *Allow Online Access* on; see
   [blender](references/blender.md#live-blender).
4. **The brief and the go-ahead.** What the model is for, its size, and the
   concept they accept. The human also answers before any run over the credit
   limits in section 6.

Never ask for the key in chat, and never write it into a file you create. Read
it from the secret store inline, as section 2 does.

## 2. Set up Tripo3D

Once per machine:

```bash
node --version                      # needs 22.12 or later
npm install -g tripo-cli            # installs the `tripo` command
tripo login --key "$(security find-generic-password -s tripo3d-api-key -w)" \
  2>&1 | sed -E 's/tsk_[A-Za-z0-9_-]+/tsk_<hidden>/g'
tripo doctor                        # every check "ok": true
```

`tripo login --key` tries both regions, keeps the one that accepts the key and
saves it in `~/.tripo/config.json` with mode 0600, so no later command needs
the key. A zero balance in `tripo doctor` is a warning, not a failure.

Use `tripo-cli`, Tripo's official tool, for every Tripo call. The older
`Tripo-Developer/tripo-mcp` server crashes on start and drives a Blender
add-on that no longer exists. The Tripo Bridge add-on in Blender only takes
models that a person sends from the Tripo website.
[setup](references/setup.md#routes-that-do-not-work) has the detail.

## 3. Write the spec

Before any picture, write `spec.md` with the human: what the model is for,
the target engine, its size in metres, which face is the front, each part and
the side it is on, the materials, the parts that Blender will build instead
(thin parts, glass, foliage), and the game mesh budget. Choose a quality
tier: an AAA hero model gets 2048-pixel views, Tripo's most detailed settings
and a bake onto a game mesh.
[concept](references/concept.md#the-spec) has the fields and the tiers.

When the concept shows a whole scene, such as a furnished room, ask the
human where the player can go, what they can use, how close the camera comes
and what the scene's budget is. Then sort every item into a tier: interactive
(its own AAA run), set dressing (a cheaper run, copies reused), background (a
picture on a card or in the wall's texture, no run) or backdrop (one wide
picture). When an item is unclear, put it in the background. The human moves
items between tiers before anything is spent. A separate run for each item
gives better models than one run for a group.
[scenes](references/scenes.md) has the tiers, the inventory, how to measure
each item, and how to draw each item on its own from the scene.

## 4. Make the concept art

The concept is the design target. The human gives it, or you make two to four
candidates with an image model that takes reference pictures, and the human
accepts one. It shows the whole object alone, in a three-quarter view from a
little above, in soft neutral light on a plain background.

Image models confuse an object's own left and right. Name each face that
shows by its place in the picture ("the face on the LEFT of the picture is the
front"), and leave the hidden sides out of the concept prompt.
[concept](references/concept.md#concept-art) has a prompt that passed.

## 5. Make the reference views

Tripo3D copies its input pictures: shape, proportions, surface and colour. A
fault in a picture comes back in the mesh, and a new run costs the credits
again. So:

1. **Write a checklist** from the spec and the concept alone: each part,
   its side, ratios and colours that can be measured.
2. **Make the front** from the concept: straight on, level with the middle of
   the object, from far away, on a plain white or light grey background, in
   soft even light. Pass it before you make anything else.
3. **Make the left, back and right** from the concept and the passed front.
   "Left" is the object's own left side. When a view will not take the right
   outline, flip its passed opposite view and edit only its surface.
4. **Paint thin parts out** (antennas, wires, rope), and leave glass out.
   Blender builds them.
5. **Prepare and measure** the views:

   ```bash
   blender --background --factory-startup \
     --python <skill-dir>/tools/prepare_views.py -- \
     pictures/crate views/crate --size 2048
   ```

   It gives the views one scale and ground line, a plain or transparent
   backdrop (`--alpha`), and figures: how far opposite views agree in outline
   (views that passed in the test scored 0.97 to 0.99), each view's
   proportions and colour, and warnings.
6. **Have them reviewed** by a separate reviewer, another agent or a person
   who did not make them, whose job is to fail them against the concept and
   the checklist. Run Tripo3D only on views that passed, and write down the
   points the reviewer let through, for the Blender finish.

[pictures](references/pictures.md) has the prompts, the camera, background
and light rules, the rules for characters, props, buildings and organic
models, Tripo's own picture tools, and the reviewer's brief.

## 6. Generate the base model

**Choose the input.** Four passed views give the best mesh; name the files
`front.png`, `left.png`, `back.png` and `right.png`, as `prepare_views.py`
does. One passed front view also works. A quoted prompt works too, with less
control.

**Choose the model.** Without `--model`, every run uses P2, which costs about
three times as much as H3.1.

| Model | Flag | Dry-run estimate | Use it for |
| --- | --- | --- | --- |
| H3.1 | `--model tripo-v3.1` | 10 to 50 credits; a picture with detailed PBR maps is 40; AAA settings are 60 to 70 | Detailed solid objects: statues, props, rocks, AAA models |
| P2 (default) | `--model tripo-p2` | 100 to 130 credits; a plain picture is 110 | Clean low-poly topology, quads |

**Dry-run it.** A dry run sends nothing and spends nothing. For an AAA model:

```bash
tripo make views/crate/front.png views/crate/left.png \
  views/crate/back.png views/crate/right.png \
  --model tripo-v3.1 --seed 7 -p geometry_quality=detailed \
  -p face_limit=500000 -p pbr=true -p texture_quality=detailed \
  -p texture_version=v3.5-20260815 -p delight=true \
  --name crate -o tripo-out/crate --dry-run --json
```

`valid` must be `true` and `errors` empty. Each entry in `warnings` is a
setting the CLI removed, so that requirement will not be met; settle it
before paying. `generation_credits_estimate` is the list price of the
generation alone. For a standard prop, drop `geometry_quality=detailed` and
lower `face_limit`; [generation](references/generation.md) has the
parameters.

**Choose the route.** When the human has a Tripo account and a fal.ai
account, compare the two before you pay: the dry run's credits at the
human's own rate per Tripo credit (list price USD 0.01), against fal.ai's
current rate for its Tripo endpoint. Check `tripo balance` too, because
credits already bought are already paid for. fal.ai's H3.1 endpoints lack
`delight`, `texture_version` and 8K textures, so a request that needs them
goes direct. Show the human both figures.
[generation](references/generation.md#tripo-direct-or-falai) has the steps.

**Run it** without `--dry-run`. The command blocks until the model,
`preview.png` and `task.json` are in the `-o` folder, then prints one JSON
line. Take the model's path from its `model_file` field, because the file name
changes with the options (`pbr_model.glb`, for example). Look at
`preview.png` before you go on.

**Keep the raw result.** Download links expire after about five minutes, and
a later model version gives another mesh from the same seed, so the downloaded
files are the only copy:

```bash
mkdir -p assets/raw/crate
cp tripo-out/crate/* assets/raw/crate/      # model, task.json, preview.png
```

Commit that folder, or keep it with the project's source assets, beside the
spec, the concept and the passed views. Every Blender step reads this copy
and never the network, so a rebuild gives the same files.

**Stop and ask the human:**

- before any run estimated at more than 50 credits, any P2 run, and any batch
  whose estimates add up to more than 150 credits;
- after exit code 4, not enough credits, because every retry fails the same
  way: give the human `tripo topup` and wait;
- before `tripo redo`, because it is a new paid run with a new seed and no dry
  run.

## 7. Finish it in Blender

All five scripts run with no window and never use the network.

**Find the front.** Tripo's docs give +x as a generated model's forward axis,
and the test run on 2026-11-27 faced +x. Blender's front view looks along +y
and shows the side that faces -y, so turning +x to -y is `--turn -90`. Not
every mesh follows the default, so render the raw model first and look at
`front.png`:

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/preview_model.py -- \
  assets/raw/crate/<model>.glb build/crate-raw --size 640
```

It writes `front.png`, `side.png` and `top.png` in a few seconds.

**Finish it:**

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/finish_model.py -- \
  assets/raw/crate/<model>.glb build/crate.glb \
  --height 0.75 --name crate --turn -90 --levels 0.4,0.12 --texture 1024
```

The script bakes every transform into the vertices, joins the parts into one
object and merges doubled vertices. It turns the model by `--turn` degrees
about the vertical axis, scales it to `--height` metres, centres it and
stands its lowest point on the ground. Then it shrinks textures longer than
`--texture` texels and writes `crate.glb`, plus `crate-1.glb` and
`crate-2.glb` cut to 40% and 12% of the triangles. Its last line,
`FINISHED {...}`, gives the size, the shrunk textures, and each file's
triangles and bytes. Only `--height` is required. `--turn` defaults to 0, and
without `--levels` or `--texture` it makes no copies and keeps the textures.

Render the finished file the same way and look again. If it faces the wrong
way, change `--turn` and finish again from the raw file. Never rotate the
exported file.

**Check it against the views.** `compare_views.py` renders the finished model
the way `prepare_views.py` framed each view, and measures how far the
outlines agree. A good Tripo3D crate scored 0.93 to 0.95 against its four
views. Look at the overlay of any view that scores well under that, and give
the pictures to the same reviewer.
[blender](references/blender.md#checking-the-model-against-the-views) has the
detail.

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/compare_views.py -- \
  build/crate.glb views/crate build/crate-compare
```

**Fix in Blender before you pay for a new run.** Scale, facing, pivot, one
dimension off the spec, triangle count, texture size, colour, small lumps
and holes, fused parts and thin parts left out of the pictures are Blender
work. Go back to Tripo3D only when the shape itself is wrong.
[blender](references/blender.md#which-fix-goes-where) has the table.

**Bake an AAA model onto a game mesh.** `bake_maps.py` cuts the detailed
model down to a game mesh, or takes your own with `--low`, and bakes colour,
normal, roughness and metalness maps onto it. It took a 440,650-triangle crate
to 30,000 triangles with 2048-texel maps in 37 seconds, with the same outline
agreement:

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/bake_maps.py -- \
  build/crate.glb build/crate-game.glb --triangles 30000 --size 2048
```

**For the web, hand the engine what it reads.** Finish one GLB per model, in
the form the engine takes: baked levels of detail or none, depending on whether
the engine makes its own, and textures compressed in the format it reads.
[blender](references/blender.md#for-the-web) has the steps, with one browser
engine's asset tool as a worked example.

**Use live Blender to try things,** such as sculpting a hand or comparing
views. Every change that ships goes into a script that rebuilds the model
from the raw file, because a hand edit cannot be repeated or reviewed, and
the next regeneration loses it. If the project already builds its models with
Blender scripts, add these steps to that build instead of shipping this
script's output.
