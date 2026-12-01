# Tripo3D models, finished in Blender

Rules for making 3D models with Tripo3D and refining them in Blender, from a
written spec to an engine-ready GLB.

This file is for agents without Agent Skills support. If your tool supports
skills, install the `tripo3d-blender/` directory instead. It has the full
detail in eight reference files and five Blender scripts, and the agent reads
each reference only when a task needs it.

## The rules

**1. Take the base from Tripo3D, do the fine work in Blender.** Each Tripo3D
run costs credits and gives a different mesh after a model update. Blender is
free and a script repeats exactly. Pay for a new run only when the shape is
wrong; size, facing, lumps, colour and triangle count are Blender fixes.

**2. Write the spec, then get the concept accepted.** Before any picture,
write the model's use, target engine, size in metres, front, parts by side,
materials, the parts Blender will build, and the game mesh budget. Make two
to four concept pictures, or take the human's, and have the human accept
one. Name each visible face by its place in the picture, because image models
confuse an object's own left and right.

**3. Break a scene into items, and model only what the player cares
about.** Tripo3D makes one object per run. Ask the human where the player can
go, what they can use, how close the camera comes and what the budget is.
Then sort every item into a tier: interactive (its own AAA run), set dressing
(a cheaper run, copies reused), background (a picture on a card or in the
wall's texture, no run) or backdrop (one wide picture). Put unclear items in
the background, and let the human move items between tiers before you spend
anything. Walls, floors, glass, rope and chains are Blender builds. Draw each
item that gets a run on its own from the scene, naming each unusual part and
each material colour in words.

**4. Make matched views, and have them reviewed before you pay.** Make the
front first, then the left, back and right from the concept and the passed
front; "left" is the object's own left. Use a plain backdrop and soft, even
light. Paint thin parts out. When a view will not take the right outline,
flip its passed opposite and edit only the surface. Prepare the views with
the skill's `prepare_views.py`, then give them to a separate reviewer, another
agent or a person, whose job is to fail them. Run Tripo3D only on views that
passed.

**5. Use the official CLI.** Install `tripo-cli` with npm (Node 22.12 or
later) and sign in with `tripo login --key`, reading the key from the system's
secret store inline. The older `Tripo-Developer/tripo-mcp` server does not
work, and the Tripo Bridge add-on in Blender only receives models a person
sends from the website.

**6. Never handle the key in chat.** The human stores it in the secret store
(on macOS, the keychain service `tripo3d-api-key`). Do not ask for it, print
it, or write it into a file.

**7. Name the model and dry-run first.** Without `--model`, every run uses P2,
about three times the cost of H3.1 (`--model tripo-v3.1`). A dry run
(`--dry-run --json`) checks the request and estimates the credits for free.
Ask the human before any run over 50 credits, any P2 run, or a batch over 150
credits. AAA settings (`geometry_quality=detailed`, detailed textures) cost
60 to 70 credits. When the human has both a Tripo account and a fal.ai
account, price the run both ways before paying: the credits at the human's
own rate per Tripo credit (list price USD 0.01), against fal.ai's current
rate for its Tripo endpoint. Take the cheaper route that supports every
setting, and show the human both figures.

**8. Keep the raw download.** Links expire after about five minutes and a
model update changes the mesh, so copy the model, `task.json` and
`preview.png` into the project before anything else.

**9. Finish headless, from the raw file.** Bake the transforms, merge the
seam vertices, turn the front round (Tripo's forward axis is +x), set the
height, put the foot on the ground, shrink the textures and cut the levels of
detail in a Blender script that reads the raw file. Compare the model with
the views (`compare_views.py`), and look at rendered previews after every
change.

**10. Merge seams before repairs.** A GLB stores every texture seam as
separate vertices. Merge them with `remove_doubles` before filling holes,
splitting parts or cutting the mesh down, or the seams count as holes and the
mesh tears. The glTF importer's `merge_vertices` option does not join them.

**11. Bake AAA models onto a game mesh.** Keep Tripo's detailed mesh as the
source, and bake its colour, normal, roughness and metalness onto a game mesh
of the budgeted triangles (`bake_maps.py`).

**12. Approve in the game, not in the studio.** A model judged under
Blender's default light is not judged. Render it in the game's light, at the
game camera's distance, at the shipped preset, beside its concept crop. Settle
materials and light before any model, and verify a scene against its concept
photos with numbers and a blind comparison. The pipeline is in
`tripo3d-blender/references/pipeline.md`, and it holds for any
image model that makes the concept art and views.

**13. For the web, hand the engine what it reads.** One GLB per model,
compressed textures in the format the engine takes, levels of detail in a form
it understands, and each file loaded once then instantiated. Importers differ
between engines, so read the target engine's documentation. null3d is one
worked example in `tripo3d-blender/references/blender.md`.

**14. Live Blender is for trying things.** Sculpt and compare views in the
open Blender, then write the same steps into the build script. A hand edit
cannot be repeated or reviewed.

**15. Stop on credit errors.** Exit code 4 means not enough credits; retries
fail the same way. A timed-out run is still billed: resume it with
`tripo task watch <task_id> --download` instead of running it again.

**11. A concept picture sets the mood, never the geometry.** Generated views
are independent inventions: they move items, disagree with themselves, and
cannot be made to agree by redrawing. The match target is a set of images
painted from renders of the real scene, one per camera. Read the concept for
palette, contents and composition; measure the scene for size. Prove a picture
can be reproduced by a camera before trusting it as a target.

**12. A scene is finished in the target engine, in its own light.** Judge every
model in the target engine's light at the output camera distance, never in a
studio render. A model that only passes under a neutral studio light is not
approved.

**13. Realism is light first.** No ambient term carries the room; every pool
has a visible fixture; the light map stores a direction so normal-mapped
relief shades; every prop takes one light regime and is seated by contact
occlusion. Surface detail and the grade come after the light. A fill-lit room
cannot be rescued by more polygons.

**14. The concept is also the fidelity target.** A target painted from a thin
render inherits its thinness. Measure the concept's object count, edge density,
luminance spread, warm-light share and material detail for every judged view;
build the scene to those numbers; prove the render reaches them before painting
any target; then let the repaint finish the picture and never invent content.

**16. Choose a material's route by measured detail.** A photoreal surface needs
photographed height, albedo and roughness at the density the camera resolves.
Take a licensed scanned set first for every material class that shows at play
distance, and use generated or procedural work for unique forms and for wear
and grime layers. Judge every route at play distance in the scene's own light,
and record which route each material took.

**17. Every judged view carries an itemised inventory, and the comparison is a
loop.** A count of objects is not evidence: list every concept item with its
asset id or the word missing, its apparent size and its status, and fail the
view while any row is missing or misplaced. Run the loop after every build
without being asked: draw, inventory, measure, fix the largest player-facing
gap, draw again, until nothing moves.


**18. Remove what a rebuild replaced.** The asset library holds the build's
sources, its current output and the shipped files. Delete superseded levels,
replaced maps, tuning backups and models no longer placed by any scene, in the
same change; keep licence notes and audit the shipped manifest both ways.

**19. Check every placed transform.** Position, yaw and pitch, size and
scale, support and contact, neighbour gaps and facing are recorded and verified
from every judged camera; an item that is turned, scaled or offset wrongly
counts as missing. A reviewer re-derives each transform from the concept and
the plan and fails what the numbers cannot reproduce.

**20. Confirm the design's numbers with the author before building.**
Dimensions and relative dimensions, openings, object counts and places,
material routes and the light plan are confirmed in a short review, recorded
with every accepted departure, and revisited in the parity loop. A wrong
dimension costs a shell rebuild and a light rebake.

## Editing this skill itself

This file is the rules, for your project. If you are changing the skill rather
than using it, `CONTRIBUTING.md` in its own repository has the conventions.

**Write nothing with one project in mind.** The skill is used on games,
products, films and one-off models by people you will never meet. A rule, an
example, a tool or a paragraph that only makes sense for one project's scene,
asset layout, engine version, folder names or art direction does not belong
here. State the general rule and leave the project out.

Test before you commit: for every sentence you add, ask whether a reader on a
different project could follow it. If not, rewrite it or cut it. Project
detail belongs in that project's own documents, not in this skill.

The one exception is a named third-party tool that the skill chooses to
recommend, such as the web engine it prefers: that is a recommendation for
every reader, not a description of one project.
