# From a concept picture to an engine scene

A model can pass every check and the room still look wrong. This is how a
scene is made so that cannot happen: the concept is measured, the material and
the light are settled before any model, and nothing is approved until it
matches the picture in the game's own renderer.

Open this reference when you are building a scene or a room for a game, or
when a finished scene has to be judged against its concept pictures.

## One target photo, chosen before anything else

Pick **one** concept photo as the strict target: usually the master view.
Judge every change against that photo and that photo alone. Other pictures of
the same place are context, not gates.

Two reasons. A scene that tries to satisfy a day shot and a night shot at once
is pulled in two directions and matches neither. And a picture is a single
moment: its light, its palette and its weather are one arrangement, and half
of it cannot be borrowed.

If the game must show more than one look, tune the look the target photo
shows, then make the others follow it. Do not average them.

## The rule that this file exists for

**A model approved in a studio is not approved.** Blender's default light, a
neutral backdrop and a three-quarter hero view flatter almost anything. The
player sees the model in the game's light, at the game's camera distance, with
the game's post-processing. Judge it there or not at all.

## The six stages

Each stage has a gate. A gate is a number with a tolerance, plus a blind
comparison by someone who did not build the thing. A gate that has never
failed is not a gate.

| Stage | What comes out | Gate |
| --- | --- | --- |
| 0. Specification | Camera poses and a measured look spec from the concept | Landmarks reproject within a few pixels |
| 1. References | One crop and a view sheet per item | Silhouette, proportion and colour match the crop |
| 2. Material and light | A material standard, a calibration chart, an approval board | Each material matches its concept crop under the scene's own light |
| 3. Models | One engine-ready GLB per item, baked to the standard | Each model matches its crop in the game's light and preset |
| 4. Assembly | The scene placed against the reconstructed cameras | Every object lands within a short distance of its picture position |
| 5. Light and post | Baked light, probe grid, post chain | Histogram, key-to-fill and glow match; fairness invariants hold |
| 6. Verification | Canonical frames and their numbers | Metrics inside tolerance and a blind viewer cannot tell picture from render |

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

**Two things get built before any model:**

1. **A calibration chart**, rendered in the engine: an 18% grey card, colour
   patches and a row of roughness spheres, lit by the scene's own rig. Compare
   it with the concept's measured values and solve the exposure and grade so
   mid-tones and colours land on the picture.
2. **An approval board**: every material class at play distance, in the scene's
   light and post chain. This board is the only place a material is judged.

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

## Stage 5: light and post

Bake the light the fixtures actually throw into a light map and a probe grid.
Set the post chain against the concept's measurements, not by taste: bloom so
that the same share of pixels glows as in the picture, occlusion so props sit
on the floor, a grade that matches the palette, depth of field only where the
player is not aiming.

Keep the invariants the game needs - the surfaces a player plays off lit by
one fixed rig, a glare band behind the balls, a bed that does not change with
the hour.

### What the first real scene taught

These cost the most time when they were missed. They hold for any engine and
any scene.

- **The biggest gap is usually brightness, not detail.** The first measured
scene rendered at luminance 32 against its photo's 62. Before rebuilding
anything, measure the frame's mean luminance, its black and white points, and
the same figures from the photo. A scene can be half as bright as its target
and still look "finished" to the person who built it.
- **Tune the sky and the exposure before the materials.** A deep-blue night
background where the photo has a pale dusk cannot be graded into a match, and
no material change will fix it.
- **Not every engine's effects are on.** Most ship bloom, ambient occlusion,
reflections and colour grading switched off. Turn them on and tune them
against the photo before blaming the models; it is usually the largest single
step towards the picture.
- **If the camera cannot stand where the photo was taken, matching is
impossible.** Add a named camera per target photo, addressable from the page
so a headless renderer can use it, and prove each lands where it claims.
- **Keep the scene to what the photo contains.** Every invented prop is a
difference to explain and a reason the frame will not match. Where a rule of
the game says a piece belongs to the player, decide deliberately: match the
picture, or record the difference. Do not let it be an accident.
- **Take the palette from the photo.** Sample the stone, timber, cloth and
metal from the crop and drive the materials' colours from those samples.
Matching by eye at the end is slower and worse.
- **Size by what the picture shows.** A piece the plan names at one size and
the photo shows at another is a decision to make early, not a model to rebuild
late.
- **Fidelity comes before performance and size.** Choose what matches, then
measure the cost and decide. A cheap scene that does not match has failed at
the only job it had.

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

Concept pictures are often generated, and they contradict themselves: two
views lit from different sides, joins that cannot be built, a scale that does
not close. The rule: the master view wins, and where the picture contradicts
itself, regenerate the concept. Never bend the engine to a picture that cannot
be built, and record the departure with its reason and its numbers.

## Credits

The harness costs no credits: it renders and measures locally. Credits go to
base shapes only. A scene measured at every stage re-runs fewer paid models,
because a wrong shape is found before a bake, not after a review.
