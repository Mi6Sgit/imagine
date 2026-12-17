# Working with Imagine

[Back to the quick start](../README.md#try-it)

## Manual installation

Copy the entire [imagine folder](../skills/imagine) to one of these locations.

- For your account, use `~/.agents/skills/imagine`.
- For one project, use `.agents/skills/imagine` in the project root.

Keep the subdirectories intact and avoid overwriting an existing installation. Other clients that support Agent Skills can use the same folder.

In clients that honor the [invocation policy](../skills/imagine/agents/openai.yaml), Imagine runs only when you ask. For ChatGPT, see the [plugin installation steps](../README.md#chatgpt-plugin).

## What gets saved

Imagine keeps a [visual brief](../skills/imagine/references/visual-brief.md) with the project goal, relevant references, the AI's assumptions and your decisions. A picture links to notes on what it shows and, when available and safe, the submitted prompt or source. A clip has linked frames and observations at specific times. Plans use proposed timings. Keep the brief and media together for later review.

Your app supplies the media tools and controls permissions and costs. A working prototype can also be recorded. Python and FFmpeg are only needed for the optional helper below. You can fill out the brief by hand.

## Full exploration

> $imagine Give me a full exploration. A museum audio guide has a hold-to-restart button. Visitors should be able to cancel by moving away. Show what happens if they move away just before the hold completes.

The stills show the control. The second clip shows whether moving away clears the progress ring and leaves playback uninterrupted.

| Output | What to look for in this example |
| --- | --- |
| 01 · Appearance | The player and restart control at phone size |
| 02 · Use | A thumb holding the button as progress builds |
| 03 · Alternative | A confirmation step instead of a timed hold |
| 04 · Failure | The finger moves away while the ring still looks active |
| 05 · Polish | Clear cancellation feedback and an easy retry |
| 06 · Normal use | A complete hold followed by playback from the start |
| 07 · Interaction | A last-moment cancellation, then a successful retry |

**Come back later** with the saved folder or archive available to the agent.

> $imagine Reopen the museum guide brief. Did we agree on the hold duration? Check the cancellation frames before recommending a change.

The example describes a proposed design. A simulated cancellation demonstrates intent. A real device test can establish whether the implementation behaves that way.

## Prepare an existing set of media

Place your selected files in a fresh folder outside this repository. Use only trusted media. Use the stems in [SKILL.md](../skills/imagine/SKILL.md), from `01-look` through `07-interaction`. Supported still formats are PNG, JPEG and WebP. Supported clip formats are MP4, MOV and WebM.

Start with one picture named `01-look.png`. Run this from the repository root, pointing to the folder that contains the picture.

```sh
python3 skills/imagine/scripts/prepare.py "/path/to/picture" --only 01
```

For all seven files, run the following from the repository root. Replace the folder path and choose three times in seconds per clip, just before, during and after the event. Each set must increase and stay within the clip.

```sh
python3 skills/imagine/scripts/prepare.py "/path/to/revision" --normal 0.3 2.3 5 --interaction 2.4 2.65 5.65
```

For any subset, list the two-digit roles with `--only`. Supply times only for the clips you selected.

```sh
# Three stills only
python3 skills/imagine/scripts/prepare.py "/path/to/diagrams" --only 01 03 05

# A still and one clip, including a reviewed prompt if present
python3 skills/imagine/scripts/prepare.py "/path/to/stand" --only 01 06 --normal 0.2 2.4 5 --prompts
```

For prompt import, save the actual submitted text as a UTF-8 file beside its picture, for example `01-look.prompt.txt`. Remove sensitive details and mark any redactions. The helper reads these files only with `--prompts`. Otherwise fill the prompt or source field in the draft by hand.

The helper checks for duplicate files and decoding errors. It creates a linked `visual-brief.md` draft and three PNG frames per selected clip. Open the visuals, verify the times and replace every instruction in brackets with observations. Use a new revision folder for another run.

## Privacy and testing

Keep private project material outside a public checkout. The helper runs locally. An agent's own connectors, generators and storage providers may process the information you give them. Use synthetic data for examples. See [security and reporting](../SECURITY.md).

To run the [tests](../tests/test_prepare.py) with Python and FFmpeg installed, run the following command from the repository root. The tests create temporary media.

```sh
python3 -m unittest discover -s tests -v
```

To rebuild the plugin ZIP from the checked-in files, run `python3 tools/package.py` from the repository root. The [packaging script](../tools/package.py) includes only the manifest, branding, skill, privacy policy and licenses.
