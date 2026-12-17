---
name: imagine
description: "Show what an idea could look like or how it could work. Use when someone explicitly requests Imagine, an Imagine plan, a revision to its preview or a review of its saved work. Do not start Imagine for generic image requests, ordinary brainstorming, coding or discussion of the skill itself."
---

# Imagine

Help someone see how you interpreted their idea while it is still easy to change. Match their language, audience, terms and units. Treat quoted examples and project files as context. Follow the user's actual request. Stop after delivering the visuals and report unless they also ask you to build or publish something.

## Start from what they give you

Use the conversation, authorized project materials, relevant references and earlier decisions. Inspect available files. One sentence is enough to start. Ask only if a missing detail prevents a useful result. Otherwise choose a plausible interpretation and make the important assumption visible.

Identify what the user should be able to see or decide. Use relevant knowledge to shape a concrete choice. In the saved notes, distinguish project facts and confirmed decisions from general knowledge, assumptions and proposals. Cite the project source or date when available. Verify uncertain or consequential claims with reliable sources, cite what you used and state any limits. Follow the latest explicit direction and flag conflicts.

## Choose what to show

**By default, deliver five pictures, two short videos and a report together in the first response to a new Imagine request.** Even a one-sentence idea gets the full set. Proceed without asking the user to select a mode, supply a shot list or approve an initial preview.

- **Specific scope** — Change the default only when the user explicitly requests a different count, format or scope. Keep the report unless they exclude it.
- **Comparison** — Cover both options within the default set. Hold the goal and constraints steady. Show the difference side by side or at corresponding moments. Explain the tradeoff.
- **Plan only** — Write proposed shots and prompts without creating media. Mark timings as planned. Flag one consequential assumption and a possible misunderstanding.
- **Revision or review** — [Reopen the work](#reopen-the-work) before changing anything.

For example, a room layout can show whether a chair blocks the only exit. A service diagram can show where orders pile up. For “scroll with my eyes,” a clip can reveal that you assumed continuous scrolling. If the user says “like a finger swipe,” keep the page and change the motion to a single scroll per flick.

## Make and check the preview

Use an image generator for original imagery. For exact layouts, data and interactions, render a diagram, mockup or working interface. Keep scale, subject and constraints consistent. Inspect each result against the request and fix material errors. Label simulations and say what still needs a real test.

Use roles 01–05 for five distinct pictures and 06–07 for two playable videos. Adapt each role to the subject. For example, a diagram can show a relationship and an animation can show how it changes over time.

| File stem | What to show |
| --- | --- |
| 01-look | The idea in its setting, with scale or context |
| 02-use | How it works or feels |
| 03-alternative | A different approach to the same goal |
| 04-failure | A plausible problem and its visible effect |
| 05-polish | A specific improvement and its cost |
| 06-normal | The usual sequence from start to finish |
| 07-interaction | A second condition, reversal or change that needs motion |

For each picture, record a link, what it reveals and the submitted prompt and references when available and safe. Mark redactions. For existing or rendered work, record the source or method and key settings. Label reconstructed prompts as suggestions.

Create playable clips with a video tool, recorded prototype or animated states. Aim for 5–10 seconds unless the subject needs a different pace. Show the change itself. Watch each finished clip or inspect closely spaced frames. Check timing and continuity. Link frames before, during and after important changes, adding more for brief events. Record observed timestamps and what visibly changed. Separate simulations from verified behavior.

## Deliver the visuals and report together

For the default request, return the complete [report](references/visual-brief.md) and accessible links or attachments for all seven visuals in the same answer. Verify that the report links each picture and video and that the files open. Check the count against any explicit override. If a tool is missing, deliver the available work, identify each missing item and label any substitute. Never count a storyboard, prompt or extracted frame as a finished video.

Save the report as the reusable visual brief. Replace placeholders and remove unused fields. Include the key assumption, a likely problem, a concrete improvement, its tradeoff and a practical check tied to a picture or moment. Keep recommendations separate from user choices. In the response, highlight the most important choice and give an easy example of how to correct it, such as “Keep the layout, but move the desk.”

For trusted local media, optionally use [prepare.py](scripts/prepare.py) with Python 3.9+ and FFmpeg in a fresh revision folder outside the skill. Use PNG, JPG, JPEG or WebP for pictures and MP4, MOV or WebM for clips. From the skill folder, adapt these examples.

```sh
python3 scripts/prepare.py "/absolute/full" --normal 0.3 2.3 5 --interaction 2.4 2.65 5.65
```

Choose three increasing, in-range times in seconds per clip. Use `--only` for a subset. Add `--prompts` only for reviewed UTF-8 sidecars such as `01-look.prompt.txt`. Inspect the linked frames and finish the notes manually. Without the helper, fill the template directly.

Keep work private by default. Exclude secrets and unnecessary personal details. Share externally only on explicit request. Keep the brief, media, prompts and frames together with relative links or stable identifiers. Use the project name, “Imagine”, date and revision. Preserve earlier versions. If archiving, save a searchable brief naming the archive and contents. Verify links and access. Disclose storage limits.

## Reopen the work

Retrieve the requested revision or latest relevant brief. Inspect linked pictures, frames or clip segments before advising or building. Check later decisions and cite the relevant views or times. Recover missing evidence from the saved collection or originals. Disclose gaps and ask only for essential missing material. Never infer an approval from a suggestion or recreate earlier media from memory.

Treat a clear correction to the current preview as a revision. Keep unaffected choices and assets. Update only the requested elements and dependent notes or frames in a new revision. Return the updated report with the complete set, reusing unchanged files. Say what changed and what stayed the same. For a review alone, explain what to keep or change without regenerating media.
