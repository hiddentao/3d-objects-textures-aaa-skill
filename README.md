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
thing matches its concept, and gates each step on a measurement: the concept is
measured and its camera fitted, materials and light are settled before any
model, every model is approved in the game's own renderer at the shipped
quality preset, objects are placed by camera fit, and the result is verified
against the concept photos with numbers and a blind comparison.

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

For a whole scene, the skill also treats the concept as a fidelity target,
not only a mood board. The design's numbers (room dimensions and the space
around the focal object, openings, object counts, placements, material routes
and the light plan) are confirmed with the author before building; every judged
view carries an itemised inventory whose every concept item has an asset id or
is marked missing; and the render is drawn, inventoried, measured and fixed in
a loop that runs after every build. Large assets ship as small metadata plus
binary parts so the loading screen keeps moving. The rules below are the short
version; the pipeline reference is the long one.

The mesh copies its input pictures, so the cheapest fix is a better picture.
The skill has the agent write a spec, get concept art accepted, and make the
front, left, back and right views from it, in one scale and one light. A
script measures how far the views agree, and a separate reviewer, another
agent or a person, tries to fail them against the concept. Only pictures
that pass go to Tripo3D. In the project this skill comes from, eight models
made this way each took one run.

For a whole scene, such as a furnished room, the skill fixes the order that
makes the result match its concept. The concept pictures set the mood, the
palette, the contents and the composition, never the geometry: generated views
are independent inventions that drift and disagree, and redrawing does not
reconcile them. The match target is a set of images painted from renders of the
real scene, one per camera. Light and materials are settled before any model,
every model is judged in the target engine's light at the output distance, and
the scene is verified against its targets with numbers and a blind comparison.

Realism is treated as a lighting problem first: no ambient term carries the
room, every pool has a visible fixture, the light map stores a direction so
normal-mapped relief shades, every prop takes one light regime, and contact
occlusion seats it. The light is judged by its edges, not only its brightness:
the points of light, the contact shadows, the cast shadows and the reflections
are each audited against the target. Surface detail and the grade come after
the light.

Materials start generated or procedural, judged at play distance. Where that
falls short, a free scan takes over: Megascans on Fab, free since November
2026 under the Fab Standard License and searched with its Free pricing filter,
or the CC0 Poly Haven and ambientCG libraries. The route is for every material
class in a scene, not only walls, and the licence is recorded with the maps.

Placement follows the pictures front to back. What stands in front of what is
decided from the target, the relatives are placed, and a reviewer who did not
place them writes the order down and fails any item hidden by something that
should be behind it.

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
- five Blender scripts that run with no window. They prepare and measure the
  view pictures; finish a raw model (transforms, seams, facing, height,
  ground contact, texture size and levels of detail); render previews;
  compare the finished model with the views; and bake a detailed model onto
  a game mesh;
- the hand-off to a web engine, with one browser engine as a worked example;
- tested Blender code for common repairs, and a table of when a paid Tripo3D
  step is worth it instead;
- what to do for every CLI exit code;
- rules written for any project: nothing here depends on one scene, engine or
  art direction.
- a pipeline for a whole scene or room, so the finished thing matches its
  concept pictures in the game: measure the picture and fit its camera, settle
  materials and light before any model, approve every model in the game's own
  renderer at the game's preset, place objects by camera fit and front-to-back
  order, then verify with numbers and a blind comparison;
- a material reference pass: generated or procedural maps first, judged at
  play distance, then a free scan from Fab or the CC0 libraries for any item
  that falls short, with the source and licence recorded and the maps derived
  by steps another person can rerun.

## The rules

1. **Take the base from Tripo3D, do the fine work in Blender.** Pay for a new
   run only when the shape is wrong.
2. **Write the spec, then get the concept accepted** by the human.
3. **Break a scene into items,** and model only what the player cares
   about; the rest stays in the background.
4. **Have the views reviewed before you pay.** A fault in a picture comes
   back in the mesh, and a new run costs the credits again.
5. **Use the official CLI.** `npm install -g tripo-cli`, then
   `tripo login --key` with the key read from the secret store.
6. **Keep the key out of chat.** The human stores it; the agent never asks
   for it or prints it.
7. **Name the model and dry-run first.** The default P2 model costs about
   three times as much as H3.1, and a dry run shows the cost for free. With
   both a Tripo and a fal.ai account, compare the two routes' prices before
   paying.
8. **Keep the raw download.** Links expire in minutes and a model update
   changes the mesh.
9. **Finish headless from the raw file,** compare it with the views, and look
   at rendered previews after every change.
10. **Merge seams before repairs,** or every seam counts as a hole.
11. **Bake AAA models onto a game mesh.**
12. **For the web, hand the engine what it reads.**
13. **Use live Blender to try things,** then write the steps into the build
    script.
14. **Stop on credit errors.** Retries fail the same way.
15. **Build with one agent, judge with another.** Every stage gets an
    adversarial reviewer that did not build it and is told to attack the work.
    A builder never passes its own work.
16. **Approve in the game, not in the studio.** A model judged under Blender's
    default light is not judged. Render it in the game's own light, at the
    game camera's distance, at the shipped quality preset, beside its concept
    crop.
17. **Settle materials and light before any model,** and verify a whole scene
    against its concept photos with measurements, not opinions. See
    [the pipeline](3d-objects-textures-aaa/references/pipeline.md).
18. **A concept picture sets the mood, never the geometry,** and the match
    target is painted from a render of the scene. It also sets the fidelity
    standard: measure the concept's object count, edge density, luminance
    spread and warm-light share, and build the scene to them.
19. **Realism is light first:** no ambient fill, a visible fixture for every
    pool, a directional light map, contact occlusion and one light regime per
    prop. Judge the light by its edges: points of brightness, contact, cast
    shadows and reflections, audited against the target.
20. **Choose a material's route by measured detail.** A photoreal surface needs
    photographed height, albedo and roughness, so free scans come first for
    every material class that shows at play distance: Megascans on Fab searched
    with its Free filter, or the CC0 libraries. Generated and procedural work
    supplies unique forms and wear layers. Record the licence, derive the maps
    by recorded steps, and never enter the owner's credentials.
21. **Pass the parity gate before painting a target.** Measure the render
    against the concept's detail numbers on the same crops; fix the scene, not
    the picture, when it falls short. A repaint may finish a frame but may not
    add content it lacks.
22. **Place by front-to-back order,** and have a reviewer who did not place the
    items check the order in depth from every judged camera.
23. **Confirm the measurable design with the author before building.** The
    room's dimensions and relative dimensions, the openings that must stay,
    the object counts and places, the material routes and the light plan are
    decisions. Review them as numbers and pictures, record every accepted
    departure from the concept, and revisit the check in the parity loop. A
    wrong dimension is a shell rebuild and a light rebake.
24. **Carry an itemised inventory for every judged view, and run the loop.**
    List every concept item with its asset id or the word missing, its size and
    its status; a count is not evidence. Draw, inventory, measure, fix the
    largest player-facing gap, and draw again until nothing moves. Run it after
    every build without being asked.
25. **Check every placed transform.** Position, yaw and pitch, size and scale,
    support and contact, neighbour gaps and facing are recorded and verified
    from every judged camera; an item that is wrongly turned, scaled or offset
    counts as missing, and a reviewer re-derives each transform.
26. **Remove what a rebuild replaced.** The library holds the build's sources,
    its current output and the shipped files. Delete superseded levels,
    replaced maps, tuning backups and models no longer placed, in the same
    change; keep the licence notes and audit the shipped manifest both ways.
27. **Ship large assets in parts that load progressively.** Keep a small
    metadata file and put its payloads in separate binary files, never inside
    one multi-megabyte JSON and never base64, so each part counts and the
    loading bar advances part by part. Measure the longest silent gap on a
    cold start, not only its total.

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
scene from its concept to a verified frame, in 455 lines. The eight files in
`references/` cover setup, the concept, scenes, input pictures, generation,
Blender, the scene pipeline and errors, and the agent reads each one only when
a task needs it.
`tools/` holds the five Blender scripts that the skill runs.

Outside the skill directory, `tools/validate.mjs` checks the skill against the
spec and its own conventions, and `tools/selftest.sh` runs the Blender scripts
on a test model.

## Testing the scripts

```bash
./tools/selftest.sh                 # BLENDER=/path/to/blender if it is not on the path
```

It builds an awkward model, finishes it, checks every output file, renders
the previews, prepares and compares reference views, and bakes the model onto
a lighter mesh. It takes about 25 seconds and spends no Tripo3D credits.

## Contributing

Issues and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md)
covers the checks a change goes through: the `humanizer` skill over any prose
you add, the validator, and the Blender self-test.

```bash
node tools/validate.mjs
```

## License

[MIT](LICENSE).
