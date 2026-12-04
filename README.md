# Concept art to AAA-quality 3D objects, materials and scenes

An [Agent Skill](https://agentskills.io) that takes an agent from a concept
picture to AAA-quality 3D game objects, textures and scenes that match it: concept art and reference
views from an image model of your choice, such as fal.ai or Higgsfield; base
meshes with [Tripo3D](https://www.tripo3d.ai); the finish in
[Blender](https://www.blender.org); and the hand-off to whichever engine the
project ships on.

For one model the agent writes the spec, gets concept art accepted, makes
matched reference views from every side and has them reviewed, then pays for
one Tripo3D run. It keeps that mesh and makes every refinement in Blender: size,
facing, cleanup, repairs, baking onto a game mesh, procedural materials,
texture size, levels of detail and GLB export.

For a whole scene or room it fixes the order that decides whether the finished
thing matches its concept, and gates the costly steps on a measurement: mood
art, a true-size mock-up lit by its planned fixtures and signed by the author,
calibrated materials, models, a frozen production bake, parity against
the concept on matched framing, and final targets painted from the parity
render.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Validate](https://github.com/hiddentao/3d-objects-textures-aaa-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/hiddentao/3d-objects-textures-aaa-skill/actions/workflows/validate.yml)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-spec%20compliant-7c3aed)](https://agentskills.io/specification)

## What this is

Each Tripo3D run costs credits, and a model update gives a different mesh for
the same request. An agent that fixes a model by tweaking the prompt and
running again spends credits and loses the earlier result. Blender costs
nothing, and a script gives the same output every time. So this skill splits
the work: Tripo3D makes the base shape, and Blender does everything after it.

The skill also records the setup details that are easy to get wrong. The
official `tripo-cli` is the route that works for an agent, signed in from a
key kept in the system's secret store. The older `tripo-mcp` server and the
Tripo Bridge Blender add-on both look right and fail. The default model costs
about three times as much as the one most jobs need. And a GLB stores every
texture seam as separate vertices, which breaks simple Blender repairs unless
the seams are merged first.

For a whole scene, such as a furnished room, the skill fixes the order that
makes the result match its concept. The concept pictures set the mood, the
palette, the contents and the composition, never the geometry: generated views
are independent inventions that drift and disagree, and redrawing does not
reconcile them. So the design's numbers (the room's size, the space around the
focal object, the openings, the object counts and places, the material routes
and the light plan) are fixed on a true-size mock-up, with every item as a
low-fidelity mesh built in Blender from the finished model's envelope, origin
and mount (never a flat card). The mock-up carries two sign-offs: first a clay
pass at one flat mid-grey under neutral shading, drawn as wall elevations and
a plan, signed by the author for placement alone; then the same meshes at
their planned flat albedo and roughness, lit by the planned fixtures, signed
again for light alone. Both come before any final picture, paid run or
production bake. Each group of neighbours gets its own close mock-up at true
size before the whole room, and every mock-up is a low-fidelity render; the
reference picture that feeds an item's run is a separate, high-fidelity
drawing. The light pass runs on the lit mock-up. The placement sheet also names
the set the opening camera must see, and only that set is measured against the
first-frame budget; everything else is staged to arrive after it. Every item
carries a role before it is modelled, and the role sets its texture size,
triangle cap and levels of detail; a model over its cap needs the author's
signed exception with its cost. The first-frame budget is named before
production, against a mid-range phone and a 20 Mbit/s network: at most 20 MiB
downloaded, 80 MiB resident, 24 pipelines, 800,000 triangles and 200 draws,
all inside 20 seconds to the first drawn play frame; the full scene stays
inside the device's texture budget.
Materials, models and the production bake come after, and every model is judged
in the target engine's light at the output distance. Before the production bake,
three gates find a surface that would draw black: the material audit, live-lit
frames, and a quarter-density preview bake audited frame by frame against a
recorded allowance of dark surfaces. The room keeps its calibrated page while
the props pack into their own, both from the same bake scene; density sets the
split and every page is a cost against a budget. Every bake names its one light
UV set and proves it lit the packed layout, and every texture pads each island
into a gutter before the mips and the codec. The scene is measured against the
concept on matched framing, and each final target is painted from that parity
render for finish only.

Realism is treated as a lighting problem first: no constant, unoccluded ambient
term carries the room; a fill is allowed only with a believable source; lights
go through one tested conversion from lumens and Kelvin under one fixed
exposure; each area the light plan marks lit has a source close enough for its
gradient; wall objects cast baked shadows; every visible fixture glows from its
real output; the light map stores a direction where normal maps must shade;
every prop takes one light regime and is seated by a contact shadow. A display
space carries one visible strip and one source at it, aimed down the lining, so
an item that moves meets the same light. The live scene is held to its chosen
look frame by mean luminance and tonal histogram; a whole-frame gap is fixed at
exposure before any lamp. The light is judged by its edges as well as its
brightness: the points of light, the contact shadows, the cast shadows and the
reflections are each audited against the concept.

A material's route follows its surface class, as studios choose it: a calibrated
scan for natural, irregular surfaces such as stone and rough timber; a
procedural layout, often with scanned material inside, for tiles, brick bonds,
boards and trims; a shared base-material library for hard-surface props;
procedural masks over scanned imperfection layers for wear and damp. A project
may record its own order. Albedo comes from a calibrated reference inside its
class band, never from a picture's pixels. Free scans come from Megascans on
Fab, free since November 2026 and searched with its Free pricing filter, or the
CC0 Poly Haven and ambientCG libraries, with the licence recorded beside the
maps.

Every frame number follows one metric contract, with a golden set of pictures
and expected values that any implementation must reproduce; the skill's
measuring script refuses mismatched framing and stale captures. Every gate has
a negative control that must fail and a threshold with its source. Placement
follows the signed table and the pictures front to back; each placed mesh is
audited by its real box, with no pair interpenetrating beyond a declared
tolerance, every item naming what holds it, and the author settling an unclear
support or touch. A reviewer who placed nothing re-derives every transform.
Every judged view
carries an itemised inventory, and the render is drawn, inventoried, measured
and fixed in a loop after every build. One command rebuilds the scene, and
every rebuild is diffed. For a browser, large assets ship as small metadata
plus compressed binary parts, inside a memory budget per device class, so the
loading screen keeps moving.

The mesh copies its input pictures, so the cheapest fix is a better picture.
The skill has the agent write a spec, get concept art accepted, and make the
front, left, back and right views from it, in one scale and one light. A
script measures how far the views agree, and a separate reviewer, another
agent or a person, tries to fail them against the concept. Only pictures
that pass go to Tripo3D. In the project this skill comes from, eight models
made this way each took one run.

A scene concept, such as a furnished room, becomes an inventory of items,
each in a tier the human confirms: interactive items and set dressing get
their own pictures and runs, background items stay as pictures on cards or
in the wall's texture, and the view outside is one backdrop. Blender puts
the scene back together. For AAA work, the skill asks Tripo3D
for its most detailed mesh and bakes it onto a game mesh. For the web, it hands each model to the project's engine as an engine-ready
GLB with compressed textures.

The agent gets:

- setup steps, tested on macOS, that keep the API key out of the chat;
- a spec, quality tiers and tested prompts for concept art and for each view,
  including a way to fix a side view's outline by flipping the view opposite;
- a way to break a scene concept into items and draw each one on its own;
- a review loop for the input pictures: a checklist written from the target,
  fresh candidates for each view, and a separate reviewer that measures each
  one before any credits are spent;
- a generation flow that dry-runs every request for free first, picks the
  model on purpose and asks the human above set credit limits;
- seven Blender scripts that run with no window. They prepare and measure the
  view pictures; finish a raw model (transforms, seams, facing, height,
  ground contact, texture size and levels of detail); render previews;
  compare the finished model with the views; bake a detailed model onto a
  game mesh; audit a placed scene for a card standing in for a solid object,
  interpenetrating props, an item nothing holds and a support its geometry
  contradicts; and measure concept pictures, targets and engine frames by one
  contract, checked against a shipped golden set;
- the hand-off to a web engine, with one browser engine as a worked example;
- tested Blender code for common repairs, and a table of when a paid Tripo3D
  step is worth it instead;
- what to do for every CLI exit code;
- rules written for any project: nothing here depends on one scene, engine or
  art direction.
- a pipeline for a whole scene or room in seven stages, gating only the costly
  steps: mood art and cameras, the lit mock-up review, materials, models and
  dressing, a freeze and the production bake, parity, and final
  targets with verification;
- one table of gates and thresholds, each with its source, and a negative
  control for every gate;
- a material route by surface class, albedo from a calibrated reference
  inside its class band, and free scans from Fab or the CC0 libraries with the
  licence recorded and the maps derived by steps another person can rerun;
- a texture-padding pass for a game asset: bake a margin, dilate each UV
  island before the mips and the codec, and check the seams at play distance.

## The rules

These are the same rules, in the same order, as [AGENTS.md](AGENTS.md).

1. **Take the base from Tripo3D, do the fine work in Blender.** Pay for a new
   run only when the shape is wrong.
2. **Write the spec, then get the concept accepted** by the human.
3. **Break a scene into items, give each a role, and model only what the
   player cares about;** the rest stays in the background. The role (focal
   object, interactive, near dressing, far dressing or background) sets the
   item's texture size, triangle cap and levels of detail before it is
   modelled: props 512 texels a side, hero props 1,024, room 1,024 except
   stone and floor 2,048, table 2,048. Anything placed more than once shares
   one level-of-detail set, anything beyond the first metre of play distance
   gets at least two, and a model over its cap needs the author's signed
   exception with its cost.
4. **Make matched views, and have them reviewed before you pay.** A fault in
   a picture comes back in the mesh, and a new run costs the credits again.
5. **Use the official CLI.** `npm install -g tripo-cli`, then
   `tripo login --key` with the key read from the secret store.
6. **Never handle the key in chat.** The human stores it; the agent never
   asks for it or prints it.
7. **Name the model and dry-run first.** The default P2 model costs about
   three times as much as H3.1, and a dry run shows the cost for free. With
   both a Tripo and a fal.ai account, compare the two routes' prices before
   paying.
8. **Keep the raw download.** Links expire in minutes and a model update
   changes the mesh.
9. **Finish headless, from the raw file,** compare it with the views, and
   look at rendered previews after every change.
10. **Merge seams before repairs,** or every seam counts as a hole.
11. **Bake AAA models onto a game mesh.**
12. **Approve in the game, not in the studio.** Render each model in the
    game's own light, at the game camera's distance, at the shipped preset,
    beside its concept crop.
13. **For the web, hand the engine what it reads.**
14. **Live Blender is for trying things,** then write the steps into the
    build script.
15. **Stop on credit errors.** Retries fail the same way.
16. **Build a scene in seven stages, gating only the costly steps:** a paid
    run, a production bake and a final target each wait for signed inputs. See
    [the pipeline](3d-objects-textures-aaa/references/pipeline.md).
17. **A concept picture sets the mood, never the geometry.** Make a few mood
    and colour-key pictures; read them for palette, contents and composition,
    and count what they hold. The final target is painted from the parity
    render for finish only; a paintover of the lit mock-up is a light and
    colour key with no new content. For several views of one scene, dress one
    picture and rotate its camera with a multi-angle model (fal.ai's Qwen Image
    Edit Multiple Angles and equivalents), so the contents stay consistent;
    the rotations are still concept art, not geometry.
18. **The mock-up review:** for a scene with a shell, or with sizes or places
    the author has not confirmed, a true-size mock-up of low-fidelity meshes
    built from each item extracted from the approved concept pictures, with
    its envelope and origin, at its real size, place and facing (never a flat
    card), at one flat mid-grey under neutral shading in the clay pass, with
    no designed fixture and no light map, drawn as orthographic elevations of
    every wall, a top-down plan and the judged views; the placed-mesh audit
    runs before the author sees it and fails on any undeclared overlap and on
    any item whose declared support its geometry contradicts or that nothing
    holds. The author confirms the item list, the wall story and the light
    pools before the build and walks every judged view and the plan while it
    is drawn, then signs the placement sheet for the item list, sizes,
    clearances, supports and touching pairs; the sheet also names the set
    the opening camera must see, and only that set is measured against the
    first-frame budget, with everything else staged to arrive after it. The
    lit review follows: the same
    meshes at their planned flat albedo and roughness, lit by the planned
    fixtures with shadows, reflection probes and a fixed exposure; the author
    reviews the light alone and signs the light sheet (light plan, each
    camera's lens and heading) before any final picture, paid run or
    production bake.
19. **Run the light pass on the lit mock-up after the clay pass is signed,**
    and sign light alone: grey at sRGB 128 to judge the light alone, then the
    planned albedos, then a hue pass; regions within 0.5 stop of the concept,
    and the activity's lighting standard as an illuminance test. Placement
    stays frozen by the clay signature, and the author signs the light sheet.
20. **Realism is light first, and use alongside it:** no constant, unoccluded
    ambient term; fill only from a believable source; one tested conversion for
    live and baked lights; sources where the light plan marks lit; baked
    wall-object shadows; openings in the same units; split a number into its
    sources before changing a light. The scene's amount of clutter and wear is
    chosen with its design and carried from the concept through the mock-up to
    the materials and parity. Wear and tear is the second realism indicator
    beside clutter: paint it into the albedo, roughness and normal maps or
    build it as geometry, keep each map's mean inside its measured band, and
    never rely on live decals over baked light.
21. **Every visible source glows from its real output,** and bloom is one
    fixed, threshold-free spread.
22. **Choose one colour pipeline by test,** and read light ratios on a linear
    capture.
23. **Choose a material's route by its surface class,** and take albedo from
    a calibrated reference inside its class band, never from a picture.
24. **Judged cameras match the concept's framing** within 5 degrees of lens
    and heading, or only region-matched measures block.
25. **Measure by one contract,** with a golden set any implementation must
    reproduce; stale and mis-sized captures are refused.
26. **Every gate has a negative control and a threshold fixed in advance,**
    with its source.
27. **Every judged view carries an itemised inventory, and the comparison is
    a loop** run after every build: framing, then light, then content, then
    materials, then post.
28. **Check every placed transform** from every judged camera; an item turned,
    scaled or offset wrongly counts as missing.
29. **Keep every item out of the zones others own,** with a measured clearance
    per item and a test over the scene data.
30. **One command rebuilds the scene, and every rebuild is diffed.**
31. **Freeze before the production bake, and tie the bake to its sources;**
    light intensities are scales applied at load.
32. **Every scene reads its placements from one registry:** a bake, capture or
    collision scene never holds coordinates of its own, and a test fails when
    a copy differs by more than 1 cm.
33. **Fail loudly on missing baked data.** A missing or mismatched bake stops
    the scene; it never falls back.
34. **Remove what a rebuild replaced,** in the same change, and audit the
    shipped manifest both ways.
35. **For a browser, ship compressed, counted parts inside a budget:** binary
    payloads beside small metadata, a repacked atlas, compressed HDR light
    maps, a memory budget per device class, and no silent loading gap over a
    second on any device. Name the reference device and network before
    production: a mid-range phone and 20 Mbit/s, with a 10 Mbit/s floor. Pass
    the first-frame line: at most 20 MiB downloaded, 80 MiB resident, 24
    pipelines, 800,000 triangles and 200 draws, inside 20 seconds to the drawn
    play frame; the download halves at 10 Mbit/s. Keep the full scene inside
    256 MiB of textures on a phone and 512 MiB on a desktop, never bypass the
    engine's texture cap, and never raise the shared heap past its supported
    maximum without a measurement. Count the costs the asset list hides:
    sequential fetches, duplicate downloads, textures decoded before they are
    visible, pipeline builds and the copies a phone keeps per texture. A model
    streamed after the first frame is a budget entry.
36. **Build with one agent, judge with another.** A builder never passes its
    own work, and the author signs each gated step.
37. **Know the five changes that do not help:** more polygons everywhere,
    early targets or redrawn concepts, tuning a number to hit a mean, chasing
    the concept's object count, and small blind tests or whole-frame scores
    across framings.

## Requirements

- A paid Tripo3D API account at
  [developers.tripo3d.ai](https://developers.tripo3d.ai) (international) or
  [developers.tripo3d.com](https://developers.tripo3d.com) (China mainland),
  with credits. Tripo's terms give paid users the rights to their models,
  publishing and sale included. Free users' models belong to Tripo.
- Node.js 22.12 or later, for `tripo-cli` 0.11.4.
- Blender 5.x, with the `blender` command on the path.
- For live control of an open Blender, Blender Lab's
  [MCP add-on and server](https://projects.blender.org/lab/blender_mcp).

Tested on 2026-11-20 with `tripo-cli` 0.11.2, Blender 5.3.0 and Node 24 on
macOS. The path from concept to finished model was tested on 2026-11-27 on
Linux with Blender 5.3.0, dry runs of `tripo-cli` 0.11.4, Nano Banana Pro for
the pictures and one H3.1 run, both through fal.ai.

## Install

This skill follows the
[Agent Skills specification](https://agentskills.io/specification), so you
install it the same way in every tool: copy the `3d-objects-textures-aaa` directory
into the folder where your tool looks for skills. Do not rename the directory.
The spec requires it to match the skill's name.

```bash
git clone https://github.com/hiddentao/3d-objects-textures-aaa-skill.git
```

Then copy the skill directory to the right place:

| Tool | Project-level | User-level |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex CLI, ChatGPT desktop | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` |
| GitHub Copilot, VS Code | `.github/skills/` | `~/.copilot/skills/` |
| Gemini CLI, Zed | native skills support | see tool docs |

For example, for Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r 3d-objects-textures-aaa-skill/3d-objects-textures-aaa ~/.claude/skills/
```

To get updates with `git pull`, use a symlink instead:

```bash
ln -s "$PWD/3d-objects-textures-aaa-skill/3d-objects-textures-aaa" ~/.claude/skills/
```

### Claude Code plugin

Run these two commands in a shell, or as slash commands in a session:

```bash
claude plugin marketplace add hiddentao/3d-objects-textures-aaa-skill
claude plugin install 3d-objects-textures-aaa@3d-objects-textures-aaa-skill
```

### claude.ai and the Claude desktop app

The chat apps install skills from a zip file that has the skill folder at its
root:

```bash
cd 3d-objects-textures-aaa-skill
zip -r 3d-objects-textures-aaa.zip 3d-objects-textures-aaa/
```

Their sandbox has no Blender, so there the skill can help plan a model but not
finish one. Use it in a coding agent on your own machine to run the commands.

### Any other agent

Most tools without skills support read [AGENTS.md](https://agents.md). Copy
[`AGENTS.md`](AGENTS.md) to your repo root. It has a short version of the
rules. For the full detail, copy the skill directory into your repo as well,
so your agent can open the [references](3d-objects-textures-aaa/references/) and run
the [scripts](3d-objects-textures-aaa/tools/).

## Using it

Ask for the outcome. The agent reads the skill and follows it:

- "Set up Tripo3D on this machine. The API key is in the keychain under
  `tripo3d-api-key`."
- "Make a weathered stone lantern, 2.2 m tall, from `lantern.png`. I need a
  GLB with two lower levels of detail and textures no larger than 512 texels."
- "Make the lantern in `concept.png` as a 3D model. Have the input pictures
  reviewed against the concept before you spend credits."
- "Here is a concept of a games room. Make the pool table, the chairs and the
  trophy cabinet as separate AAA models for our web game."
- "The statue's hands look melted. Fix them in Blender without generating it
  again."

The agent shows the credit estimate and waits for your answer before any run
over 50 credits, any run on the more expensive P2 model, and any batch over
150 credits.

## How it is laid out

`3d-objects-textures-aaa/SKILL.md` takes one model from setup to a finished GLB, and a
scene from its concept to a verified frame, in 500 lines. The nine files in
`references/` cover setup, the concept, scenes, input pictures, generation,
Blender, the scene pipeline, the studio craft under each scene stage, and
errors, and the agent reads each one only when a task needs it.
`tools/` holds the seven Blender scripts that the skill runs.

Outside the skill directory, `tools/validate.mjs` checks the skill against the
spec and its own conventions, and `tools/selftest.sh` runs the Blender scripts
on a test model.

## Testing the scripts

```bash
./tools/selftest.sh                 # BLENDER=/path/to/blender if it is not on the path
```

It builds an awkward model, finishes it, checks every output file, renders
the previews, prepares and compares reference views, bakes the model onto a
lighter mesh, and checks the measuring script against its golden set. It takes
20 to 70 seconds and spends no Tripo3D credits.

## Contributing

Issues and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md)
covers the checks a change goes through: the `humanizer` skill over any prose
you add, the validator, and the Blender self-test.

```bash
node tools/validate.mjs
```

## License

[MIT](LICENSE).
