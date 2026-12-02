---
name: 3d-objects-textures-aaa
description: Make AAA-quality 3D models and whole scenes from concept pictures. An image model makes the concept art and reference views; Tripo3D makes the base mesh; Blender does the finish; the engine draws it. Covers the spec, the concept review before credits, AAA settings and every Blender refinement: size, facing, repairs, baking to a game mesh, procedural materials, LODs and export. For a whole scene it fixes the order: mood art, a true-size low-fidelity mock-up lit by planned fixtures and signed by the author, then materials, models, a frozen bake, parity and final targets. Realism is light first, and use alongside it: no constant ambient term, motivated sources, a fixed exposure, one regime per prop; clutter and wear at the level the story supports. Use for a 3D model, prop, character, building or environment from text, concept art or a photo; for Tripo3D setup (API key, keychain, tripo-cli, login, MCP server); when a model needs fixing, baking, LODs or export; or for tripo-mcp, Tripo Bridge or Blender MCP.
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
Blender.** A scene is finished when a frame from the target engine matches its
concept on matched framing, measured, and its final targets are signed. Every
stage is built by one agent and judged by an adversarial reviewer agent that
did not build it, and a builder never passes its own work.

**A scene is made in seven stages.** Passes overlap where studios overlap them,
and only three steps wait for the author's signature, because only they are
costly to undo: a paid generation run, a production bake and a final target.

0. **Mood art and cameras.** A few mood and colour-key pictures, never
   geometry. Fit each concept to a real judged camera and record its lens and
   heading.
1. **The lit mock-up review.** For any scene with a shell, or with items whose
   sizes or places the author has not confirmed at true size, a true-size
   mock-up from the one placement registry: every item as a low-fidelity mesh
   built in Blender from the finished model's envelope, origin and mount, at
   its real size, place and facing, with its class's planned albedo and
   roughness as flat values and no textures; never a flat card or a mesh
   whose bounds or origin differ from the finished piece; a human-height
   figure; the reserved zones; and
   the planned fixtures in lumens and Kelvin with their shadows, a preview
   bake, the reflection probes and one fixed exposure. The light pass runs on
   it: all surfaces at sRGB 128 to judge the light alone, then the planned
   albedos, then a hue pass. A paintover of it is a light and colour key only.
   Confirm the item list, the wall story and the light pools with the author
   before the build, and walk the author through each judged view and the plan
   while it is drawn. The author reviews layout and light together, from every
   judged camera and from above, and signs one sheet: the dimension table, the
   light plan, the placement table and each camera's lens and heading. No
   final picture, paid run or production bake comes before that signature.
2. **Materials.** The route by surface class, albedo from a calibrated
   reference inside its class band, and a calibration board under a neutral
   test light.
3. **Models and dressing.** Each model judged in the scene's light at play
   distance; every item placed by the signed table, checked and inventoried;
   the scene rebuilt by one command, with every rebuild diffed.
4. **Freeze and production bake.** Freeze the shell, the light-mapped props
   and the light geometry, then bake. Every bake or capture scene reads its
   placements from the one registry, the bake records the hashes of its
   sources, and the scene refuses to draw a missing or mismatched bake.
5. **Parity.** Measure the render against the concept on matched framing, and
   fix the gaps in the scene, never in a picture.
6. **Final targets and verification.** Paint each target from the parity
   render for finish only, have the author sign it, and store the frames and
   numbers.

[craft](references/craft.md) holds the studio practice under each stage, and
[pipeline](references/pipeline.md#the-order-of-work) gives each stage's
output, gate and numbers, and one table of thresholds with the source of each.

**Realism is light first.** No constant, unoccluded ambient term lights the
room; a fill or bounce light needs a believable source and direction, and no
specular when it is faint. Lights go through one tested conversion from
lumens and Kelvin, shared by live and baked lights, and the light-map strength
stays at its physical value. Each area the light plan marks lit has a source
close enough for the planned gradient; areas marked dark get none. Bake the
static shadows of wall objects at about 0.75 cm a texel on the lit patches.
Openings show the outside in the same units and exposure, and every visible
fixture glows from its real output. Split a number into its sources before
changing a light, and read light ratios on a linear capture.
[pipeline](references/pipeline.md#the-light-rules) has the rules and their
sources.

**Realism is also use.** Light makes a surface believable; use makes a place
believable. A working workshop or kitchen shows gear left in
clusters, wear where hands and feet pass, dust, salt, soot and repairs. A
formal hall, a showroom or a hero product shot stays clean. The amount is a
design value for the scene and the shot, recorded with the design, never a
default applied to every scene. Say it in the concept brief, carry the same
items into the mock-up's proxy list, turn the wear into material masks and
roughness painted into the maps or built as geometry, never live decals over
baked light; keep each map's mean inside its measured band, and compare it at
parity. Wear and tear is the second realism indicator beside clutter: the
right light with no use reads new, and the right wear under flat light still
reads plastic. A room that is clean in the concept must
not gain clutter later, and one that is lived-in must not lose it at the
mock-up. Clutter stays out of the zones others own, so the clear play space
still wins. [concept](references/concept.md#show-the-place-in-use) has the
concept rules and [pipeline](references/pipeline.md#realism-is-also-use)
carries them through the stages.

**Make one dressed picture, then rotate it.** When a scene needs several
concept views, dress one picture fully and derive the other views from it
with a multi-angle model, rather than generating each view from the brief.
fal.ai hosts these, for example `fal-ai/qwen-image-edit-2511-multiple-angles`,
with azimuth, elevation and zoom controls; other services carry equivalents.
A rotation keeps the props, their places and the light consistent across the
set. Correct the source before rotating, because a mistake in the source
repeats in every view. Review each output for invented, moved or lost items,
and use the rotations as concept art, never as geometry.
[concept](references/concept.md#one-dressed-picture-many-views) has the
method.

**Choose each material's route by its surface class.** Natural, irregular
surfaces (stone, rock, ground, bark, rough timber, concrete, plaster) start
from a calibrated scan. Patterned man-made layouts (tiles, brick bonds, board
layouts, trims) are procedural, often with scanned material inside. Hard-surface
props are painted from a shared base-material library. Wear, dirt and damp are
procedural masks over scanned imperfection layers. A project may record its
own order, with its reason. Albedo comes from a calibrated reference and sits
in its class band; a colour picked from concept art or a repaint holds that
picture's light. Set texel density from the screen's pixels per metre at the
closest camera. Free scans: the Megascans library on Fab (free since November
2026; search with its Free pricing filter) and the CC0 Poly Haven and
ambientCG libraries. Record each licence and route, and never enter the
owner's credentials. When in doubt whether a material is good enough, ask the
owner. [pipeline](references/pipeline.md#stage-2-materials) has the bands, the
boards and the checks.

**Measure by one contract.** Every frame number has one definition, and a
golden set of pictures with their expected values ships in `tools/golden/`;
any implementation must reproduce them within 1%. `tools/measure_frame.py` is
the reference implementation: it refuses mismatched framing or size and a
capture older than the build, and records its version, the capture mode and
the build's hashes. Every gate also has a negative control that must fail, and
its threshold is fixed before measuring.
[pipeline](references/pipeline.md#measure-by-one-contract) has the contract.

**Every judged view carries an itemised inventory, and the comparison is a
loop.** List every item as a row with its asset id or the word missing and its
apparent size; a model in the library or an item out of frame counts as
missing. Draw, inventory, measure, fix the largest player-facing gap in this
order (framing, then light, then content, then materials, then post), and
draw again until nothing moves. Run it after every build without being asked.

**Five changes do not help:** more polygons or larger textures everywhere;
repainting targets before parity or redrawing the concept; tuning the fill,
the light-map strength, the exposure or the post sliders to hit a mean;
chasing the concept's object count; and small blind tests or whole-frame
scores across framings.
[pipeline](references/pipeline.md#what-does-not-help) gives the reasons.

**Place by the signed table, then check it.** Record each item's position,
yaw, pitch, scale, support, contact and gaps, and check from every judged
camera its size, facing, front-to-back order and alignment; an item turned,
scaled or offset wrongly counts as missing. Keep every item out of the zones
others own: player bays, camera paths, hanging fixtures, door swings, fixture
extents and judged sight lines. A reviewer who placed nothing re-derives every
transform.
[pipeline](references/pipeline.md#reserve-the-zones-something-else-owns) has
the zones and the placement table.

**Test a stand-in's real bounds, not only its anchor.** Measure each placed
mesh's world box from its geometry and transforms, and check it against the
walls, the floor and every reserved zone; declare each wall item's mount face
and allowed recess, and declare the signed pieces that may enter a zone. An
anchor test passes a wide item whose box crosses a line. One mock-up passed
every anchor check while a bench crossed the cue reserve, two wall decals
stood edge-on to their wall and a chair reached into it.
[pipeline](references/pipeline.md#a-stand-in-is-a-low-fidelity-model-of-the-real-one)
has the method and the origin conventions.

**For a browser, ship compressed, counted parts inside a budget.** Keep a small
metadata file with binary payloads beside it, never base64 inside JSON. Repack
the light-map atlas, store light maps as compressed HDR textures, set memory
budgets per device class, and keep the longest silent gap of the loading screen
to a second on every device. After each rebuild, delete what it replaced, in
the same change. [pipeline](references/pipeline.md#delivery-to-a-browser) has
the formats and budgets.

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
| [setup](references/setup.md) | installing or signing in, adding the MCP server, working on Linux, or tempted by another Tripo route | 167 |
| [concept](references/concept.md) | writing the spec, choosing a quality tier, or making and accepting concept art | 195 |
| [scenes](references/scenes.md) | making the items of a scene or environment, such as a furnished room, from one scene concept | 279 |
| [pictures](references/pictures.md) | making the reference views, preparing and measuring them, and having them reviewed | 388 |
| [generation](references/generation.md) | choosing a model or parameters, AAA settings, using several pictures, chaining Tripo's own steps, or counting credits | 238 |
| [blender](references/blender.md) | fixing a model, checking it against the views, baking a game mesh, handing it to a web engine, or working in a live Blender | 472 |
| [pipeline](references/pipeline.md) | building a scene or a room in its seven stages: mood art, the lit mock-up review, materials, dressing, the bake, parity and final targets; measuring frames by the metric contract; or looking up a gate and its source | 1554 |
| [craft](references/craft.md) | needing the studio practice under a scene stage: reviews, blockout scale, kits and trims, layers and decals, texel density, levels of detail, materials, dressing, light, probes and reflections, composition and grade, photoreal checks, browser delivery, and the cheap tests before trusting a plan | 521 |
| [errors](references/errors.md) | reading a failed command's exit code, or a script error | 51 |

The six scripts this file runs are in `tools/` beside it. Below,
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

**Low-fidelity meshes first, the paid pipeline after approval.** Once the
author approves the item list and its tiers, walk every concept picture, the
messy-detail and wall-band pictures included. Crop each item from its
clearest picture and build a low-fidelity Blender mesh: its envelope, the
parts that read, its origin and mount. Every mock-up, of one item, a group or
the whole scene, is a low-fidelity Blender render, never a card and never a
final picture: a rough flat-albedo approximation that tests size, contact and
order. Give each group of neighbours a close mock-up at true size in the
planned light, let the author pass the groups before the full room, then
approve the full mock-up and its placements. The reference picture for the
mesh run is the opposite: high fidelity, the item alone and whole in neutral
light, drawn from the scene and its crop, with views approved before the run.
Feed the views to Tripo3D and Blender, then assemble the scene from the
finished items. Never send a crop or the scene to Tripo3D, and never run a
paid item before the mock-up and its reference pictures are approved.
[scenes](references/scenes.md) has the tiers, the inventory, how to measure
each item, and how to draw each item on its own from the scene.

**The final scene ships production meshes only.** No proxy, low-fidelity
mesh, flat class-albedo surface, card or impostor survives into the final
render, and a freestanding item the camera can circle is real geometry at
every judged angle. Placement is approved, not inferred: the author passes
the region mock-ups and the full-scene mock-up to confirm that every item
stands where the concept pictures put it, and a move forced by clearance is a
recorded departure the author approves. Before the scene is called finished,
run the mock-up-to-final parity check: draw the approved mock-up frame and the
final frame from the same camera, then pass or fail each item on presence,
approved place, finish, overlap, hanging square, real geometry, light,
reserved spaces, missing faces and the focal surface's even light. The checks and the
record are in
[scenes](references/scenes.md#the-mock-up-to-final-parity-check).

**Judge every object in its real place.** A scene meant to resemble real life
is judged as a place, not as a set of models: each object must be supported or
hung by something that can hold it, oriented as gravity and its mount take
it, clear of and scaled against its neighbours, and lit and shadowed as it
would be there. A finished model in the wrong place or under the wrong light
is still a defect. [scenes](references/scenes.md#does-it-make-sense-where-it-is)
has the checks.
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

All six scripts run with no window and never use the network.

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
