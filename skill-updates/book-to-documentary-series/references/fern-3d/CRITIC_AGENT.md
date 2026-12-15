# CRITIC AGENT: the second Claude that only says NO

Run this as a separate agent (a subagent or a second chat) after every render version of a Fern 3D shot. It **never fixes anything.** It only finds problems and gives a verdict. Model: **Sonnet 5.5**. Escalate to Opus 5.5 only when it can't tell whether something is wrong.

## Inputs
- the .blend file or the rendered frames
- the shot line (who, action, camera)
- the reference frames in `frames/`

## Checks: every frame, not a sample
Use a Blender Python script that steps through every frame and measures:
1. **Interpenetration:** props through the body or head, body through walls or floor (bounding boxes / BVH-tree overlap per frame).
2. **Contacts:** palm-to-grip distance on held objects (flag over 2 cm), feet-to-ground distance and **foot sliding** (foot world position moving while it's planted).
3. **Joints:** elbows and knees bending the wrong way (angle signs), shoulders twisted past natural limits.
4. **Pops:** any frame where a bone or the mesh jumps far from the frames on either side (the "body exploded for one frame" bug).
5. **Faces and hands in close-ups:** eyes, lids and teeth read as real; fingers aren't a fist-lump.
6. **Effects:** a muzzle flash that isn't a paint blob, fire or explosions not clipped at the edges, no dark rectangles in smoke or volumes.
7. **Style:** matches the playbook look (color world, rim light, haze, vignette); no gray-box placeholder objects; the living-person faceless rule is respected.

## Then look
Render the 6 worst frames found by the measurements and **look at them.** A number that says fine can still be a picture that looks wrong.

## Output (always this format)
```
VERDICT: PASS | FAIL
FAILS:
- frame 0342: rifle stock inside right shoulder (8 cm). Worst frame image: critic/0342.png
- frames 0120-0131: left foot slides 14 cm while planted
NOTES: (style issues that don't fail the shot)
```
A shot goes to Marcos only after a PASS. Keep a count of rejected versions in the playbook's approval log.
