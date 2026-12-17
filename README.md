# Imagine

**Explore a project in five stills and two short clips. Keep the evidence behind the design decision.**

Imagine is an opt-in [Agent Skill](https://agentskills.io/) for exploring a design before building it. It reads the project brief, separates requirements from ideas the agent added, and saves a short visual brief with links to the media. In a later session, it can reopen the exact frames behind a recommendation.

## What does a flying car look like?

I typed `@Imagine a flying car`. Here’s how **GPT-6.3 Astra Pro** “imagined” it.

![An orange sports car with four roof-mounted rotors hovering above a seaside landing pad at sunset.](docs/images/flying-car.webp)

*Obviously, this isn’t how I imagined a flying car.*

I never mentioned rotors. The model put four on the roof. **What would you picture?**

## Try it

> $imagine Imagine this project. A museum audio guide has a hold-to-restart button. Visitors should be able to cancel by moving away. Show what happens if they move away just before the hold completes.

A polished screenshot can show the button. The second clip answers a harder question. Does the progress ring clear before the audio restarts?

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

## Install

### ChatGPT plugin

[Download Imagine-Visual-Briefs-1.0.0.zip](https://github.com/Mi6Sgit/imagine/raw/refs/heads/main/dist/Imagine-Visual-Briefs-1.0.0.zip)

In ChatGPT on the web, open **Plugins → Add ZIP file** if your account offers that option. Choose the downloaded ZIP and review the contents. In a new chat, select the Imagine skill and describe a project. Uploading a ZIP adds a personal copy. See [OpenAI’s plugin guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) for availability and workspace permissions.

The [manifest](plugin.json) lists the plugin as **Imagine Visual Briefs** in Creativity. It has one opt-in skill and no external server. [Privacy policy](PRIVACY.md) · [Get help](https://github.com/Mi6Sgit/imagine/issues)

### Standalone skill for Codex

Review the [skill instructions](skills/imagine/SKILL.md) and [optional Python helper](skills/imagine/scripts/prepare.py) before running them. In Codex with the skill installer, enter this prompt.

```text
$skill-installer install https://github.com/Mi6Sgit/imagine/tree/main/skills/imagine
```

For a manual Codex installation, copy the entire [imagine folder](skills/imagine) to `~/.agents/skills/imagine` for personal use or `.agents/skills/imagine` inside a project. Keep its subdirectories intact. Avoid overwriting an existing installation. Other clients can use the same folder if they support the Agent Skills format.

Invoke `$imagine` in Codex. In ChatGPT, select `@imagine` where the skill is already available. Publishing the source here does not install it into a ChatGPT account. The skill asks for explicit use and disables automatic invocation in clients that honor its [invocation policy](skills/imagine/agents/openai.yaml).

## What you need

- **For media creation**, use an agent with image and video tools, or access to a prototype it can render and record. The skill provides instructions. Your host supplies the tools and controls their permissions and costs.
- **For a later session**, keep the [visual brief](skills/imagine/references/visual-brief.md), stills, clips and timestamped frames together somewhere the agent can access. A brief distinguishes your choices from pending recommendations.
- **For automatic frame extraction**, use Python 3.9+ and FFmpeg on your path. The helper uses the Python standard library. The agent can fill out the template manually if needed.

If media creation is unavailable, Imagine should identify the missing deliverables and label substitutes. A storyboard counts only as a storyboard.

## Prepare an existing set of media

Place seven trusted files in a fresh folder outside this repository. Use the stems in [SKILL.md](skills/imagine/SKILL.md), from `01-look` through `07-interaction`. Supported still formats are PNG, JPEG and WebP. Supported clip formats are MP4, MOV and WebM.

From the repository root, replace the folder path and choose three times in seconds per clip, just before, during and after the event. Each set must increase and stay within the clip.

```sh
python3 skills/imagine/scripts/prepare.py "/path/to/revision" --normal 0.3 2.3 5 --interaction 2.4 2.65 5.65
```

The helper checks for duplicate files and decoding errors. It writes six PNGs under `frames/` and a linked `visual-brief.md` draft. Open the frames, check the timestamps and complete the draft. Use a new revision folder for another run.

## Privacy and testing

Keep private project material outside a public checkout. The helper runs locally. An agent's own connectors, generators and storage providers may process the information you give them. Use synthetic data for examples. See [security and reporting](SECURITY.md).

To run the [tests](tests/test_prepare.py) with Python and FFmpeg installed, run the following command from the repository root. The tests create temporary media.

```sh
python3 -m unittest discover -s tests -v
```

To rebuild the plugin ZIP from the checked-in files, run `python3 tools/package.py` from the repository root. The [packaging script](tools/package.py) includes only the manifest, branding, skill, privacy policy and licenses.

## License

[MIT](LICENSE) © 2026 Mi6Sgit. Keep the copyright and permission notices with copies or substantial portions of the software. The installable folder includes a [copy of the license](skills/imagine/LICENSE).
