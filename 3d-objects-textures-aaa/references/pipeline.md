# From a concept picture to an engine scene

A model can pass every check and the room still look wrong. This is how a
scene is made so that cannot happen: the concept sets the mood, the match target
is painted from the scene, and light is settled before any model. Nothing is
approved until it matches its target in the target renderer.

Open this reference when you are building a scene or a room for a game,
product or film, or
when a finished scene has to be judged against its concept pictures.

## The concept sets the mood; the target is painted from the scene

Use the concept pictures for what they are good at: mood, palette, materials,
contents and composition. They are not a geometry spec, and the views cannot be
made to agree with each other.

Measured on a generated set of 19 views of one room: 4 of 12 edits from the
master painted a different room; small parts drifted between views (a shade's
finish, a fireguard, the size of trophies). In the night view the two posts of
the same screen disagree by 5,866 px under the one camera its own points imply,
and one bay's two corners disagree by 410 px. A generated view is not a
projection of one arrangement of objects, so redrawing does not reconcile the
set; it buys new drift.

What the concept does fix, and must be honoured:

- **One look.** Pick the moment, the palette, the weather and the light
  direction the concept shows, and compose the scene for it. A scene that tries
  to satisfy a day shot and a night shot at once matches neither. If the output
  needs more than one look, tune the one the concept shows, then make the others
  follow it; do not average them.
- **Contents and composition.** What stands in the room, where the hero object
  sits, and how each camera frames it come from the pictures, subject to the
  space and clearance the product needs.
- **The surface language.** The materials, colours, wear and mood are read from
  the pictures and measured into the material standard.

The match target is a set of images painted from renders of the real scene, one
per camera. Those agree by construction because they start from one 3D scene.
See "Build a target set, not one picture".

## The concept is also the fidelity target

Mood and palette are not the whole of a concept. The concept also shows how much
there is: how many objects, how many lights, how much surface detail and how
much contrast. A target painted from a thin render inherits the thinness, so a
team that paints before it builds tunes itself to a flat standard and calls it
done.

Measure the gap, then close it in the scene. Measured on one project's doors
concept, at 1600 px wide, the concept carried roughly ten times the distinct
outdoor objects (about 50 against 5), twice the edge density (14.5% of pixels
above a 5 L* step against 7.1%), 1.24 times the luminance spread (L* standard
deviation 19.7 against 15.9) and 4.2 times the warm-light share (3.81% against
0.91%). No repaint can add that without inventing geometry, and a repaint that
does invent it fails the content check.

The order is fixed:

1. **Measure the concept's detail** for every judged view: objects by kind and
   count, material classes, visible light sources, shadow and reflection
   features, atmosphere, post features, and the detail numbers above.
2. **Write a detail budget** per view and per item: texel density at the closest
   camera, prop density, decal and grunge coverage, triangle budget, light and
   shadow features. Give every line a lever and an owner.
3. **Build to the budget** before any target is painted: scans and material
   layers, geometry and bevels, props and decals, light fixtures and their
   pools, atmosphere and post.
4. **Pass the parity gate.** Draw the scene from the judged camera and measure
   the same crops. It passes when every number sits in the concept's band and
   the object inventory is complete. A shortfall is fixed in the scene, with the
   lever named; it is never painted over.
5. **Paint the target for finish only.** The repaint may change palette, light
   and finish; it may not add an object, a light or a material the render does
   not hold.

A target painted before parity is a record of the shortfall, not a goal.

### Confirm the design with the author before building

The concept sets the mood; the design sets the numbers. Before a model is cut:

- Confirm the room's inside size and the distance from the focal object to
  every wall, and whether the focal object sits visually centred. These decide
  the framing, the camera limits, the lighting and the cost of the bake.
- Confirm which openings must stay and which may shrink from the concept.
- Walk the concept's walls with the author: the object counts, the places and
  what is by design absent.
- Confirm the material classes and their routes, and the light plan: the
  fixtures, the pools, the fill and where the scene must read dark.

Record the answers and every accepted departure in the plan with its reason.
Revisit the check in the parity loop when the render and the concept disagree;
a design that drifts without a decision is the fault.

## The itemised inventory, and the loop that uses it

The concept's detail budget above is a list of kinds. The inventory is a list of
*things*. Keep one table per judged view, beside that view's capture:

| Item | Class | Place in the picture | Asset id that draws it | Apparent size (px) | Status |
| --- | --- | --- | --- | --- | --- |

- One row per item: four oilskins are four rows, each rope coil its own, and a
  cue rack lists the rack and every cue. Items under about 3 px become one
  class row rather than individual rows.
- Status is `present`, `missing` or `by design` (with the plan reference).
  `Present` needs the id actually placed and drawn from that camera; a model
  that exists only in the library counts as `missing`.
- The view passes only when no row is missing and every present row's size is
  within half to twice the concept's. The header count is not the evidence.
- Refresh the table after every model, material or placement change. A table
  older than the capture beside it proves nothing.

The reconciliation loop is the default working cycle, run after every build
without being asked:

1. Draw every judged camera at the concept's size from the built scene.
2. Refresh the inventory and measure the same crops.
3. Fix the largest player-facing gap: a missing item before a tone, a
   misplacement before a tint, light before texture, geometry before post.
4. Draw again. Stop only when no row is missing and every number is in band.

### Remove what the rebuild replaced

The asset library keeps three sets and nothing else: the sources a build reads,
the current build output, and the files the client ships. After each rebuild,
delete the earlier levels, the textures whose hashes changed, tuning backups and
models no longer placed by any scene, in the same change. Keep the licence
notes. Audit the shipped manifest both ways: every listed file exists, and every
file the client loads is listed.

## Prove the picture can be reproduced

A picture is usable as a *target* only if some camera can reproduce it from the
scene it describes. Test that before you accept the art, not after the models
exist. A generated concept usually fails; a photograph usually passes.

- Choose landmarks whose geometry you know: the corners of the hero object,
  a doorway, the room's corners. Solve the camera and read the reprojection
  error.
- **A fit within a few pixels at 2000 px wide** means the picture and the scene
  agree, and the picture can be a target.
- **A fit in the hundreds of pixels** means the picture's geometry contradicts
  itself or the scene's, and no camera will reproduce it. Name the landmarks
  that disagree and by how much, then choose deliberately: redraw the concept,
  change the plan, or use the picture as guidance rather than a target. Record
  which you chose.
- **A wide lens is not a fix.** A camera fit solves for the lens, so a wider one
  spreads the same disagreement across more of the frame.

Test it on one picture before drawing the rest of the set. Ten more pictures
drawn to a contradiction is ten redraws.

## Draw concept art to the space that exists

A generated concept image invents whatever room it likes unless you tell it
otherwise: a smaller room, a wider hero object, a perspective that cannot be
taken. Draw it to the dimensions the project has.

- **Put the dimensions in the prompt and in the reference**: the room's length,
  width and height, the hero object's footprint, the clearance the product
  needs around it, the fixed furniture's sizes, and what is deliberately
  absent.
- **Put the camera in the prompt**: eye height, field of view, direction. Give
  the model a render of the real scene as the composition base wherever the
  service allows one.
- **Require the usable space to be visible.** The picture must show a place
  where the hero object can be used with the clearance the product needs. If a
  composition cannot show that honestly, change the camera rather than the
  room.
- **Keep an older picture for art direction only**: palette, light, materials.
  Never for dimensions.
- **Verify before it joins the set.** A generated image passes the same camera
  fit as any other reference.

## Build a target set, not one picture

One picture cannot serve every camera the project uses. When the output has
more than one view, produce a target image for each view that matters, from a
camera the engine can actually take.

1. **Cameras first.** Choose the shots that will be judged, and make each one a
   real camera in the project: the main view, the interaction or gameplay view,
   a second angle, a detail view. An invented camera is a picture you cannot
   match.
2. **Make each target from a render.** Render the scene from that camera, then
   have an image model repaint it, using the original concept as the mood,
   palette and light reference and the render as the composition reference.
   The repaint keeps the geometry the engine has and adds the finish the
   picture has.
3. **Prove each target.** Fit a camera to the repaint's known geometry. A
   repaint that kept the geometry fits within a few pixels; one that invented
   geometry is rejected. Store the camera with the image.
4. **Keep one place across the set.** Same palette, same time of day, same
   light logic. The shots must read as one place photographed from different
   positions.

The original concept stays the art direction even when it cannot be reproduced
exactly. It is the reason the set looks like this place.

## The rule that this file exists for

**A model approved in a studio is not approved.** Blender's default light, a
neutral backdrop and a three-quarter hero view flatter almost anything. The
player sees the model in the target light, at the output camera distance,
with the output's post-processing. Judge it there or not at all.

## The six stages

Each stage has a gate. A gate is a number with a tolerance, plus a blind
comparison by someone who did not build the thing. A gate that has never
failed is not a gate.

| Stage | What comes out | Gate |
| --- | --- | --- |
| 0. Specification | Camera poses and a measured look spec from the concept | Landmarks reproject within a few pixels |
| 0b. Fidelity budget | The concept's object inventory and detail numbers, per judged view | A reviewer re-measures it from the pictures |
| 1. References | One crop and a view sheet per item | Silhouette, proportion and colour match the crop |
| 2. Material and light | A material standard, a calibration chart, an approval board | Each material matches its concept crop under the scene's own light |
| 3. Models | One engine-ready GLB per item, baked to the standard | Each model matches its crop in the target light and preset |
| 4. Assembly | The scene placed against the reconstructed cameras | Every object lands within a short distance of its picture position |
| 5. Light and post | Baked light with direction, probe grid, contact occlusion, post chain | Pool-to-shadow ratio, histogram, key-to-fill and glow match; fairness invariants hold |
| 6a. Parity | The render measured against the concept's detail numbers | Edge share, luminance spread, warm-light share and inventory inside the concept's band |
| 6b. Verification | Canonical targets and their numbers | Metrics inside tolerance and a blind viewer cannot tell picture from render |

## Stage 0: specify from the picture

1. **Reconstruct each camera.** Measure landmark pixels in the concept photo:
   the table's corners, the door frame, two prop positions you know. Solve the
   camera from those correspondences. Without a fitted camera, a render and a
   photo can never be compared, so this comes first and it is not optional.
2. **Measure the look.** Luminance percentiles, contrast, black and white
   points, key-to-fill ratio, the palette in CIE Lab, the colour temperature of
   the highlights, where the bloom sits, and how much depth of field the
   picture has.
3. **Write the shot list.** The master view, the look the scene plays in, one
   aim or gameplay view, and one detail shot. These are the only frames that
   will be judged, so choose them once and keep them.

Output: `look-spec.json` and `cameras.json`, both checked in beside the scene.

## Stage 1: references

Cut the concept into items. For each: a crop, a silhouette, its material class,
its real size, and the views the player will see - including what the camera
sees from underneath, from behind, and from the far side in an orbit.

Reference sheets are made the way [pictures](pictures.md) says. The gate is
that the sheet agrees with the crop: same proportion within a few percent,
same silhouette, same colours within a small colour difference. Do not spend a
model run before the sheet passes.

## Stage 2: material and light before any model

This is the stage that gets skipped, and skipping it is what makes a finished
scene look flat.

**The material standard.** For every surface class in the scene - stone,
timber, cloth, leather, metal, rope, canvas, glass, paint - fix:

- the albedo family and its allowed range,
- the roughness range and what varies it,
- normal and height detail, and its scale,
- **texel density at the closest play distance**, in pixels per centimetre,
- how the surface is made: photographed, generated, or procedural in the
  model's own coordinates.

A tiled photograph shows as a patchwork on a curved surface. Procedural
material in the object's coordinates does not repeat, butt or jump tone, and
it is the right choice for planking, stone coursing and woven cloth.

**The light standard.** Fix the fixtures with their real positions, colours and
strengths, the exposure, the tone curve, and the post chain: bloom, occlusion,
reflections, grade, vignette, sharpening. Every effect in most engines is off
until it is switched on.

### Get a material reference, not a concept

A concept picture is design: it settles what a surface should look like, at the
wrong scale, with invented light and no albedo or roughness values. A AAA
surface needs a reference of its own that the maps can be derived from and
measured against. Pick the route by measured detail, not by habit.

- **Real scans first for photoreal surfaces.** A photoreal surface needs
  photographed height, albedo and roughness at the density the camera resolves;
  a generated picture invents all three. Take a licensed scanned set for every
  material class that shows at play distance: stone, slate, timber, floor,
  metal, rope, cloth, leather and paint. In 2026 the free Megascans library on
  Fab covers about 23,000 surfaces and props, and Poly Haven and ambientCG add
  CC0 sets.
- **Choose the source in licence order.** CC0 first (Poly Haven, ambientCG)
  for generic surfaces, because it carries no tracking or resale risk.
  Megascans on Fab second, free and commercial-use friendly but forbidden to
  redistribute raw. Substance 3D Assets third, usable only inside a larger
  work and tied to a subscription. Bought kits last, for shape and modularity
  that is cheap but rarely matches the material language without retexturing.
- **Generated or procedural for what a scan cannot supply.** Use it for the
  unique forms of a place, for wear, grime, soot and tide masks over a scan, and
  for materials with no honest scan at the right scale.
- **Judge it at play distance.** Put the material in the scene's own light and
  post chain on the play camera, beside the target, at the analysis size.
  Compare relief at every scale the camera resolves, colour variation, joint
  depth, wear and sheen. If it holds, it is finished.
- **Go to the web only when that falls short.** A material that cannot reach
  the standard generated or procedural gets a real photograph or scan: a CC0 or
  commercially licensed source, or the owner's own pictures, lit evenly and
  neutrally, at the highest resolution available, with its scale in frame and
  its licence recorded. Keep the source beside the maps, crop to the material
  and derive by the same steps.
- **Start with the free scan libraries.** Since November 2026 the whole
  Megascans library is free on Fab under the Fab Standard License: about 23,000
  scanned surfaces and props, usable in any engine and in commercial work, with
  base colour, normal, roughness, AO and a separate displacement map. Poly Haven
  and ambientCG are CC0. Search Fab with its Free pricing filter, so the
  results are the free assets and no paid listing is assumed, and record the
  licence each listing shows. Check a download's scan size and texel density
  before judging it; a surface scanned over 2 to 4 m at 4,096 px/m carries the
  detail most AAA props need, and its stone or slat sizes are real. The Fab
  licence forbids reselling or redistributing the raw assets: keep them in the
  private project, ship only derived maps, and record the licence. A download
  behind an account is asked of the owner; never enter their credentials.
- **Use it for every material class, not just walls.** Floor, roof lining,
  joinery, doors, cloth, leather, iron, brass, rope, canvas and the paint on
  every prop may all take a scanned set when the generated route falls short.
  Judge each at the scale it shows in the scene.
- **Derive the maps by recorded steps, whatever the source.** Remove the light
  from the base colour, take the height, then derive the normal, occlusion and
  roughness by steps another person can repeat. A generated picture supplies
  look, not measured height or albedo; it is a starting point, not a value to
  copy.
- **Match the real values, not a taste.** Albedo in linear light, the material's
  real roughness range, and relief at the sizes the material has. Wet and dry
  states and the wear the story implies are separate masks.
- **Accept on a play-distance board:** a neutral-lit swatch and the material at
  the closest play distance, in the scene's own light and post chain, judged by
  someone who did not make it. Measure density, normal tilt, cavity and colour.
- **Ask the owner when the reference is doubtful.** If you cannot tell whether
  an item's material is good enough, ask; do not proceed on a guess, and do
  not let a weak reference quietly set the material.
- **If a reference moves the heights, redo the mesh before the bake.** A changed
  height map can change displaced geometry and the light-map coordinates; that
  work belongs before the bake.
- **Say which route each class took, and why.** Generated, procedural or real,
  the record names the source and the reason so the next person can repeat it.

### What makes a surface read as real

A surface reads as real when the light finds something to catch at every scale
the camera resolves. The light pass makes relief visible; it cannot invent it.

- **Density first.** A realistic interior breakdown measured in 2025 fixed
  1,024 px/m at the closest play distance; AAA walls go higher. A 2048 map over
  a 3 m tile is 683 px/m, and its smallest readable feature is about 1.5 cm.
  Below the standard the answer is more texels, not a new material.
- **Two scales of normal.** The base normal carries the forms and joints. A
  second detail normal at a much smaller tile carries the pits, pebbles and
  chipped arrises: 2048 over a 0.5 m tile is about 4,000 px/m, or a quarter of
  a millimetre a texel. Darken the joints with cavity from the height map.
  Where the engine reads normal maps only, never fake depth with bump,
  displacement or parallax; depth that must be real is geometry.
- **Lived-in layers.** Time leaves moisture or tide staining at a wall's base,
  soot where heat or smoke reach, dust in joint lines, lichen in damp spots,
  wear on the arrises, and a sheen where hands and feet pass. Each is a mask,
  and the roughness varies with it so wet and dry answer the light differently.
  A clean single-colour surface is a game surface.
- **Colour from the target.** Measure each surface's mean hue, saturation and
  value against the target picture, not by eye. A cool blue-grey stone where
  the picture is warm brown-grey reads wrong under every light.
- **Judge it in the light.** Detail is visible only where the light has a
  direction. Give the bake a direction per texel where the format allows it, so
  a normal map bends the baked light, and measure a wall crop's detail contrast
  at play distance against the target's.
- **Audit before changing.** Measure the current density per material, the
  normal map's mean and high-percentile tilt, the height relief, the detail
  contrast and the colour; then write what the concept shows that the build
  does not, with where each shows in the picture. Change the item that buys
  the most per megabyte.
- **Audit the file that ships, not the source that was built.** For every
  item, name the file the registry or scene loads, its map sizes, the physical
  size those maps cover and the density that results. A model directory holds
  several resolutions; without distance switching the engine draws exactly the
  file the scene names, so the scene must name the highest-detail build, and
  any light-bake export must build from that same file. In the project this
  skill comes from, seven props shipped at a quarter of their built density
  and no new art was involved.
- **Use the free levers before new art.** Normal-map scale and occlusion
  strength are authored values, and their defaults are not neutral: a table
  material carried a normal scale of 0.35, which cancelled the grain at the
  closest camera. Check both on every item before rebuilding a map.
- **A baked-light set is judged by the drawn frame.** Where the albedo carries
  the room's light, its roughness and occlusion numbers are light terms, not
  material values; only the rendered result can be trusted.
- **Know the engine's texture ceiling before promising a density.** An
  optimiser cap can silently halve the shipped density; state the shipped
  density. For budget planning, a decoded map set is about 4 MB at 512, 17 MB
  at 1024 and 67 MB at 2048, mips included.
- **Close the audit in a table.** Item, shipping file, map size, density,
  normal tilt, verdict (hold, short, weak or geometry), route and cost, ranked
  by value per megabyte. Every "short" has a change; every "hold" is recorded
  as accepted.

**Two things get built before any model:**

1. **A calibration chart**, rendered in the engine: an 18% grey card, colour
   patches and a row of roughness spheres, lit by the scene's own rig. Compare
   it with the concept's measured values and solve the exposure and grade so
   mid-tones and colours land on the picture.
2. **An approval board**: every material class at play distance, in the scene's
   light and post chain. This board is the only place a material is judged.

## The photoreal pass and fail lines

A surface, a light and a frame pass when these hold. They come from the
published breakdowns and the PBR and colour references; use them as gates, not
as taste.

| Check | Pass | Fail |
| --- | --- | --- |
| 18% grey patch | 43 to 52 IRE | outside 40 to 55 |
| White cloth | 80 to 95 IRE | clipped below 80 |
| Clipped highlights | under 0.5% of pixels, excluding practicals and sky | large flat white areas |
| Albedo, non-metal | 30 to 240 sRGB | below 30 or above 240 |
| Roughness | 0.05 to 0.95 with variance | one value across the material |
| Colour chart | mean dE00 under 2, max under 5 | mean over 3 or max over 8 |
| Contact | a dark band at every join | floating props, grey halo |
| Scale | known objects within 5% of real size | a door, brick or plank visibly wrong |
| Texel density | 512 px/m mid, 1,024 px/m hero, spread within 1.3x | blur or crunch beside a sharp asset |
| Blind test | at least one artist misidentifies the render | all artists identify it at once |

- **Three scales on every surface.** Macro colour variation, a mid-frequency
  normal and roughness, and a micro detail normal with cavity in the joints.
  Uniform roughness is the strongest "game" signal.
- **The layered stack.** A tiling material, a trim sheet for repeated
  structural detail, vertex blending to break tiling, decals for unique wear
  and story, and parallax where the engine reads it. Pass: no repeat is visible
  at 2 m or at 10 m.
- **Contact before detail.** A dark, tight band at every join; a prop that
  floats at 1 m is a fail whatever its texel count.
- **Dress in clusters.** Work, storage, threshold, repair and story clusters;
  40 to 80 decals per 100 m²; keep 40 to 60% of the main route clear. Measure
  the result: silhouette events in the 0 to 5 m, 5 to 20 m and beyond 20 m
  bands; a far band as busy as the near one reads as a diorama.
- **One lens, one exposure, one grade.** Fixed focal length and exposure per
  lighting state, practicals authored by Kelvin, and a restrained post chain:
  bloom high and weak, grain 0.1 to 0.2, aberration 0.1 to 0.2 edge-weighted,
  vignette 0.1 to 0.3. The effects are barely visible in a still.
- **Audit with a patch average and its variance.** Delta E is for chart
  patches and large flat colour, not textured surfaces; one number hides real
  variation. Albedo, roughness variance, texel density, contact and the same
  room across shots are all checked before a change.
- **Close with a blind test.** At least one artist must fail to tell the render
  from the reference before the look is called done.

### The asset scorecard

Each item is judged on shape before colour, because shape errors are harder to
fix later. The pass and warn lines are chosen, not published; report which gate
failed and why.

| Gate | Metric | Pass | Warn | Fail |
| --- | --- | --- | --- | --- |
| Shape | Silhouette IoU against the orthographic reference | 0.95+ | 0.90 to 0.95 | below 0.90 |
| Proportion | Primary dimension error | 2% or less | 2 to 5% | above 5% |
| Parts | Missing or misplaced parts | none | one minor | any major |
| Scale | Absolute size against the spec | within 1% | 1 to 3% | above 3% |
| Density | Texel density at the closest play camera | within 10% | 10 to 20% | above 20% |
| Colour | Mean dE00 on masked albedo | 3 or less | 3 to 5 | above 5 |
| Roughness | Histogram overlap with the reference | 0.80+ | 0.60 to 0.80 | below 0.60 |
| Render | SSIM at the play camera | 0.85+ | 0.75 to 0.85 | below 0.75 |
| Blind | Two-alternative forced-choice preference for the target | 75%+ | 60 to 75% | below 60% |

## Stage 3: models

Per item, in the order [blender](blender.md) gives: blockout at true size,
base shape, finish and repair, bake albedo, roughness, normal and occlusion at
the density the standard fixes, cut levels of detail, encode for the engine.

**The gate, and it is the one that matters:** render the game mesh in the
approval board's light, at the game camera's distance, at the shipped preset,
and compare it with the item's crop. Silhouette overlap, colour difference,
and how the surface answers the light. A model that only looks right under a
studio light goes back.

## Stage 4: assemble by camera fit

Place objects against the reconstructed camera, not by eye and not by
coordinate. Each object has a target position in the frame; solve its place so
the render lands there. Objects standing on a known floor plane solve in closed
form.

The gate is an overlay: render, composite the concept at partial opacity, and
measure every significant object's displacement in pixels. Correct occlusion
order and correct relative sizes matter as much as position.

### Front-to-back order and relative placement

Placement is not only where an item is, but what stands in front of what. Work
the order out from the pictures and hold it, because a wrong order hides the
thing the picture shows.

- **List the order for every wall and surface:** a picture flat on the wall, a
  clock in front of it on a shelf, a bench against the skirting, a screen across
  a doorway. The concept fixes the order; it is design, not a rendering
  accident.
- **Place relatives.** A mounted item's back sits on the wall it hangs on, a
  frame is flush to its wall, a shelf stands clear by its brackets, and an item
  on that shelf stands in front of the wall and the picture behind it. Check the
  clearances in metres, and that nothing interpenetrates, z-fights or hides an
  item the picture shows.
- **Verify in depth from every judged camera.** Check each wall's mounted items
  close up, not only in the main views: nothing that should show is hidden by
  something that should be behind it, and the shadows fall in the right order,
  since a shelf in front of a picture shadows it.
- **Have an adversarial reviewer check it.** A reviewer who did not place the
  items writes the order down from the pictures, then checks the build camera by
  camera and fails any place where an item hides one the picture shows.

### Ship assets as parts that load progressively

The first thing a player sees is the loading screen, so its progress is part of
the quality bar. A frozen bar for a few seconds reads as a hang.

- Split a large asset into a small metadata file plus binary payloads beside it.
  Never embed a multi-megabyte payload in JSON and never base64 one: the parse
  alone blocks the thread that draws.
- Make each part an item the engine's asset loader counts, and make sure every
  stage (download, decode, parse, upload) feeds the progress display. A stage
  the counts cannot see is a stall by definition.
- Measure the gaps between progress updates on a cold start, not only the total
  time. Aim for no silent gap over about a second on a desktop and two on a
  phone, and re-measure after any asset change.
- For baked data such as a light map, ship the metadata, the radiance and the
  direction as separate files and fetch them together; a suite for loading and a
  test that the parts assemble are the proof.

## Check every placed transform

A model is not placed because it is in the scene. For every item write down:

- its position in the room's frame, its yaw and pitch, its size and scale;
- what it stands on, rests against or hangs from, and where it touches;
- its gap to its nearest neighbours and its place in the front-to-back order;
- from each judged camera, its apparent size in pixels, the angle at which its
  faces show, and which way it faces (front, handle, opening).

Check contact: no item floats above its support or sinks into it. Check
alignment: frames and shelves parallel to their walls, furniture square to the
room, posts vertical. Check the relation: a chair tucked to the furniture line,
a board behind a lantern, a coil clear of a bay. An item turned, scaled or
offset wrongly fails the view exactly as a missing one does.

A reviewer who did not place the items measures each transform independently
from the concept and the plan and fails any it cannot reproduce. A screenshot
alone does not pass a placement.

## Reserve the zones something else owns

Some space in a scene is not yours to fill. It belongs to a player, a camera, a
door or a fixture, and an item placed in it is misplaced even when one frame
looks fine. A rope coil that hangs inside a player's trophy bay, a prop under a
camera path or a crate inside a door swing all pass their own renders and still
break the scene.

List the reserved zones before placing anything:

- Each player-owned bay, from the floor to the head of its joinery and across
  the whole surround, not only the piece's envelope. A hook above the clear
  height still blocks the picture.
- Every camera's path and the drop of any hanging fixture, walked from each
  camera stop.
- Door swings and the clear floor at each door.
- Each light fixture's own extent and the cone it casts.
- The sight line from each judged camera to the subject it judges.

Then keep a placement table, one row per item: its home spot in the scene's own
coordinates, the spot the picture puts it at, its clearances to its neighbours
and to every reserved zone, and the camera that judges it. The builder writes
the table; a reviewer who placed nothing re-derives it from the pictures and
compares. A row with no measured clearance fails.

Assert the reservations in a test over the scene data: no item's anchor lies
inside a reserved zone, at any height, and each zone has its own test. Check the
drawn result in the browser too. Then walk the whole item list against the table
in one pass, nearest first, and walk it again after any rebuild, new prop or
change of a bay, camera or light. Misplacement returns with the next placement,
not with the item that failed before.

## Stage 5: light and post

Bake the light the fixtures actually throw into a light map and a probe grid.
Set the post chain against the target's measurements, not by taste: bloom so
that the same share of pixels glows as in the picture, occlusion so props sit
on the floor, a grade that matches the palette, depth of field only where the
player is not aiming.

### How a realistic room is lit

Published practice, and the faults it rules out. Study these before tuning,
because a fill-lit room cannot be rescued by surface detail.

1. **No ambient term carries the room.** Epic's lightmass guidance says it
   directly: "Avoid ambient lighting!" because an ambient term "reduces
   contrast" in indirectly lit areas. The target is "high contrast between the
   directly lit areas and indirectly lit areas." A brightness shortfall is
   fixed with the lamps and the exposure, not by raising the fill. A good scene
   "should look flat and boring in the Unlit view mode": the light, not the
   albedo, makes the picture.
2. **Light from the fixtures the player can see.** Naughty Dog's rooms use a
   baked GI baseline, then artists paint ambient and cloud shadows and place and
   sculpt lights by hand to match the concepts; interiors block the sky and put
   area lights outside the windows, while runtime lights carry the lamps. Every
   pool needs a visible source, and a hero lamp must light the room around it,
   not only the hero object.
3. **Bake the map's direction.** A light map that stores colour only cannot be
   bent by a normal map: all the fine relief disappears under the bake. Store a
   direction per texel where the format allows it, and pass it to the material.
   The cost is one extra texture the size of the radiance map.
4. **Seat every prop.** Contact occlusion is what grounds a mesh: baked AO,
   distance-field AO, vertex AO or a contact-shadow pass. Screen-space occlusion
   sees only what the camera sees; a baked or vertex term survives every camera.
   Unreal's own docs treat distance-field AO as the default remedy for floating
   props.
5. **One light regime per prop.** Every prop takes the room's baked light or the
   probe grid, never neither, and never a shaded copy at a different density
   from the surface it stands on. Mixed regimes read as pasted-on meshes.
6. **Spend the map on what is seen.** Light-map resolution buys the shadow
   detail; a 3.6 cm texel is a soft room. Aim for density on the surfaces the
   camera meets, and give the fine relief normal maps with real amplitude.
7. **Detail is what keeps a realistic surface from looking flat.** A realistic
   interior reference used 1,024 px/m texel density, AO and roughness packed in
   the maps, grunge to break tiling, varied roughness, and deliberately strong
   practical bulbs. Grime, edge wear and varied roughness are part of the light
   response, not decoration.
8. **Grade last.** Bloom, occlusion, reflections, the LUT and the vignette set
   the final palette and contrast. Match the target's black point, white point
   and palette; do not lift the shadows to raise the mean.

### Light is read by its edges, not only by its brightness

A room reads as lit when four things are right together. Brightness numbers
catch the large shapes; these catch the rest.

- **Points of brightness.** Every bright patch has a fixture or a reflection of
  one: a lamp core, a lit niche, a fire, a specular on a rail or a glass. A
  bright patch with nothing to explain it is a fault, and a visible fixture
  that throws nothing is the same fault the other way.
- **Points of contact.** Where two surfaces meet, shadow gathers: feet, legs,
  wall bases, a bench against the skirting. Every prop is seated, and the
  floor beneath it darkens toward the contact. A prop that floats reads as
  pasted on however good its material is.
- **Shadows.** Each fixture throws the shape that its size, height and cone
  imply, with the target's direction, length and softness. The hero object
  casts across the floor, the shades cut their own beam, windows and doors
  throw light patches, and a shadow that climbs a wall means the light sits
  below its subject. Contact and cast shadows are separate jobs: check both.
- **Reflections.** Gloss is where the room shows itself: the floor's sheen, the
  rail's highlight, brass, glass, wet patches. Match the kind of surface the
  picture shows, and the surface reads. A glossy plane with no image in it
  reads as plastic.

**Audit the picture's shadows, not only its means.** For each judged camera,
list every shadow, bright patch and reflection in the target picture, mark each
one present, missing, misplaced or too soft in the render, name the cause (a
lamp, a fixture, the bake, the occlusion or the geometry), and rank the fixes
by what they buy. This list finds what a mean brightness hides, such as a wall
that is dark because its light is weak, or a door whose hinge moved.

### What a flat render means

A render that is flat is almost never short of polygons. Check these in order;
each hides the ones after it.

| Symptom | Usual cause | Fix and measure |
| --- | --- | --- |
| Walls read flat, relief invisible | Baked light without direction, or normal maps too weak | Write the map's direction and pass it; measure the wall's shading range |
| Everything evenly lit, no pools | Ambient or a large fill carries the room | Cut the fill, raise the lamps, re-expose; measure the pool-to-shadow ratio |
| The visible lamp does not look like the source | The hero lamp's cone is aimed only at the hero object | Widen it or add a soft light for the room around it |
| Props look pasted on | No contact occlusion, shadows off, mixed light regimes | Bake or vertex AO at contact, shadows on, one regime per prop |
| Surfaces look plasticky | Flat roughness, no grime, low texel density | Material standard: density, roughness variation, grime, normal amplitude |
| Frame is bright but dull | Grade lifts the shadows; exposure raised to fix the mean | Return contrast: black point, split tone, matched palette |

Keep the invariants the product needs - surfaces the user interacts with lit by
one fixed rig, a glare band behind the balls, a bed that does not change with
the hour.

### Finding the cause of a mismatch

A frame differs from its photo for some reason. Each cause below is cheap to
test, and any of them can hide the ones after it. Measure first; changing
things by guesswork is what costs the most time.

1. **Framing.** If the camera does not match, nothing else can be judged.
2. **Exposure and white balance.** Compare the frame's mean luminance, its
   black and white points, and the same figures from the photo. A difference
   here moves every pixel at once.
3. **Light: direction, softness and falloff.** Compare where the shadows fall,
   how hard their edges are, and how the light drops across the space.
4. **Indirect light and occlusion.** Check whether corners, undersides and
   joins darken the way the photo's do. Many engines need a baked light map, a
   probe grid or ambient occlusion for this, and many ship those effects off
   until asked. A baked map without direction leaves flat walls; a fill that
   carries the room leaves no pools.
5. **Material response.** Compare highlights, roughness and colour for each
   surface class, at the size the camera sees them.
6. **Geometry and silhouette.** Compare edges, bevels and proportions. A
   bevelled edge catches a highlight that a sharp one misses.
7. **Placement and scale.** Compare each object's screen position and size.
8. **Content.** Anything the photo has and the scene lacks, and anything the
   scene adds that the photo does not have.

Then fix the earliest cause that fails and measure again. Fixing a later cause
first hides the error and wastes the work.

### Habits that prevent most mismatches

- **Give each target photo a camera that can stand where it was taken.** If the
  output camera cannot reach that viewpoint, matching cannot be judged at all.
  Make the pose data, addressable by the page, so a headless render can use it.
- **Take the palette from the photo.** Sample the main surface classes from the
  crop and drive the materials' colours from those samples.
- **Size a piece by what the picture shows.** Settle its size before the model
  is built.
- **Keep the scene to what the photo contains.** Every invented piece is a
  difference to explain. Where a product rule and the picture disagree, decide
  deliberately and record the departure.
- **Turn on the effects the engine offers before blaming the assets.** Bloom,
  occlusion, reflections and grading are commonly off by default, and they
  change how the same asset reads.
- **Favouring fidelity over performance is a decision, not a default.** Choose
  what matches, then measure the cost and decide. State that choice to whoever
  owns the budget.

## Stage 6: verify, then store

- Render the shot list at the shipped preset, headless, at a pinned viewport.
- Measure each frame against its concept photo: per-region luminance, colour
  difference, structural similarity, edge contrast, glow share.
- **Blind check:** show a reviewer the photo and the render in random order and
  ask which is the concept. If they cannot beat chance, it passes.
- **Store the frames and their numbers** in the repository and fail the build
  when a later change moves them beyond tolerance. This is what stops quality
  drifting backwards.

## Thresholds

Start here, then calibrate once on the first scene and record the calibrated
values with the scene. Do not move a threshold to make a failing frame pass.

| Measure | Start value |
| --- | --- |
| Camera fit, RMS reprojection | 4 pixels at 2000 pixels wide |
| Object silhouette overlap | 0.95 |
| Object placement error | 1% of frame width |
| Colour difference, mean and 95th percentile | 5 and 10 in CIEDE2000 |
| Region mean luminance | within 10% |
| Structural similarity | 0.85 |
| Edge contrast | within 15% |
| Glow share | within 20% relative |
| Material texel density | at least 8 pixels per centimetre at closest play distance |

## The harness

Five small tools, built once per project and reused for every scene:

| Tool | What it does |
| --- | --- |
| Look spec | Measures a picture: luminance, contrast, palette, key-to-fill, glow, depth of field |
| Camera fit | Recovers a camera from landmarks, and solves an object's place from its target pixel |
| Render compare | Renders the shot list headless, measures it against the photos, prints pass or fail |
| Material board | The calibration chart and the material samples in the engine |
| Reference store | The approved frames and numbers, with a regression check |

They need an image library or the browser the project already ships to read
pixels. Prefer the browser if the project has one: it costs no dependency.

## Roles: builders and adversarial reviewers

- **One builder per group of items**, each with its own scratchpad and its own
  credit limit, so one stuck item blocks nothing else.
- **An adversarial reviewer agent for every stage.** It did not build the thing
  it judges, it is not the same agent that passed the last review, and its job
  is to find faults, not to agree.
- **A builder never approves its own work.** A builder that says its stage is
  done has reported, not passed.
- **Brief the reviewer to attack.** Tell it what the work claims, where the
  evidence is, and that its value is what it finds. Ask for a per-item verdict,
  the file and line for every finding, and the fix. Do not tell it the answer
  you expect.
- **Findings go to a file outside the project's documents.** Accepted findings
  are folded into the plan, the research or this process, and the review files
  are deleted.
- **Grade findings, and act on the blockers before anything else.** In the first
  run of this process the reviewer found four blockers the builders had passed:
  a broken CI, asset links that only worked on the builder's machine, a flaky
  test and a camera that could see through a wall. None were visible from
  looking at the work; all were found by an agent told to break it.
- **The blind check at the end is done by a reviewer too**, and it is the one
  that decides whether the scene is finished.

Two independent reviewers are better than one at the last gate: one judges the
pictures against the concept, the other reads the code and the build. They
disagree more usefully than a single voice.

## When the concept is wrong

Generated concept pictures often contradict themselves: two views lit from
different sides, joins that cannot be built, a scale that does not close, items
that move between views. The rule is not to redraw until they agree; that does
not converge.

- The concept sets the mood, the palette, the contents and the composition. It
  is not a geometry spec.
- The match target is painted from a render of the scene, one per camera, so it
  agrees with the scene by construction.
- Never build a room to a drawn room that cannot hold the product; record the
  departure with its reason and its numbers.
- If you receive a photographed room that passes the camera fit, it can serve as
  a target; a generated room usually cannot.
- Record every deliberate departure in the plan, with the numbers that forced
  it. A departure without a number is a guess.

## Credits

The harness costs no credits: it renders and measures locally. Credits go to
base shapes only. A scene measured at every stage re-runs fewer paid models,
because a wrong shape is found before a bake, not after a review.
