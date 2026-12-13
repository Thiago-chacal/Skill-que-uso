# Code Rig and Pose Animation for Reels

## Build the reusable rig

- Define one rig with fixed bone lengths and named joints for the head, torso, arms, legs, hands and feet. Reuse the same proportions in every scene so the character does not drift between shots.

- Store poses as data that names only the joints that change from the neutral pose. Keep defaults in the rig and keep scene code focused on timing and staging.

- Build a small pose library before production, covering idle, listening, walking contact and passing, reaching, pointing, holding, turning the head, surprise, worry and determination. Add the exact contact pose a prop needs instead of forcing a generic pose to fit it.

- Search with `muse.skill_search` for pose library, stick figure and character animation QA skills before inventing a new format. Adapt what fits and keep this rig as the local production method.

## Animate for fluidity

- Time every action as anticipation, action, hold and settle. Let holds carry the acting instead of moving every joint continuously.

- Ease each joint on its own curve and stagger the delays, so the head, torso, arms and hands arrive at slightly different moments. Avoid moving the whole figure as one rigid block.

- Add living layers to every shot, including breathing, blinking, small head turns, secondary motion on clothing or props, and camera movement with inertia. Never deliver a shot where only the camera moves and the characters stand still.

- Keep one unified frame rate for characters, backgrounds, captions and effects, normally 30 fps for a vertical Reel. Draw the body on held poses within that timeline when the style needs it, and never mix a 24 fps background with 30 fps characters.

- Use a solid smear shape for fast gestures instead of motion blur. Reserve frame interpolation for photographic or 3D material, and keep it away from stick figures, line art and text.

- Change the picture about every two seconds through a new pose, prop state, framing or cut. Do not count a caption change or a slow zoom alone as a visual change.

## Composite over backgrounds

- Render or prepare backgrounds without the characters when the characters will be composited in code. Check that floors, doors and props line up with the character feet and hands before the full render.

- Keep faces, hands, key props and story documents inside the vertical safe area and clear of the caption band. Move the staging before shrinking the character.

- Check story continuity in the artwork itself, including names, counts, dates and which hand holds a prop. Fix logic errors in the scene that shows them instead of explaining them away in the report.

## Caption and check the result

- Place captions in the bottom safe area in short word groups synced to the narration. Never reuse a caption style that sits mid-screen or covers the characters.

- Inspect stills from the busiest moments before the full render, then sample frames from the finished file. Confirm that sampled frames show real character motion, readable captions and no detached limbs or covered props.

- Verify the delivered file for duration, resolution, frame rate and audio before reporting it done. Report the file path, the version, known caveats and the next concrete adjustment.

- Preserve every earlier version under its own file name when you redo a video. Deliver the new version beside the old one so the user can compare them.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Research current reference videos in the same format before a redo when the user says the animation is below the reference. Apply the findings to timing, pose count and visual change rate instead of only adding effects.

- Prototype one short scene with the rig and pose library before committing to a full video when fluidity is the open question. Compare it against the previous version at normal speed.

- Move heavy rendering or interpolation to an approved GPU route only when the local machine cannot do it in reasonable time. Keep the character rig and captions local so they stay sharp and controllable.
