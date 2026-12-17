# Imagine

**Show me what you think I mean.**

Imagine is an opt-in [Agent Skill](https://agentskills.io/) for exploring an idea before you build, explain or share it. It reads the project materials you make available and draws on relevant knowledge to show how it pictures the result. The brief tells you which details came from your project, what informed the design and what the AI added.

## What does a flying car look like?

I typed `@Imagine a flying car`. Here’s how **GPT-6.3 Astra Pro** “imagined” it.

![An orange sports car with four roof-mounted rotors hovering above a seaside landing pad at sunset.](docs/images/flying-car.webp)

*Obviously, this isn’t how I imagined a flying car.*

I never mentioned rotors. The model put four on the roof. **What would you picture?**

## Try it with your project

Start with what you want to achieve. Add references or constraints if you have them.

- **Space** — `$imagine a dining room that doubles as an office. Show whether someone can still reach the balcony with the desk chair pulled out.`
- **Product** — `$imagine a market stand that packs into a suitcase. Show me the hinges, how it opens and where setup could go wrong.`
- **Service** — `$imagine a library return system. Follow the book until someone else can borrow it. Where could it get stuck?`
- **Explanation** — `$imagine why a queue grows even when the cashier is busy. Use three diagrams with simple example numbers. No video.`
- **App** — `$imagine a simpler checkout. Compare two layouts and show how someone can recover from entering the wrong address.`

A full exploration uses five pictures and two short clips. Each has a purpose. Ask for a different mix or a planning draft when you want one. Imagine can use fewer views when some would repeat the same information. It flags requested media it could not produce.

## Inside the visual brief

- **What I picture** — A plain-language account of the goal, intended experience and the agent’s interpretation, including assumptions and project references.
- **Pictures** — A bullet for each visual with its link, what it reveals, and the submitted prompt when available and safe to save. For existing or rendered work, record the source or method.
- **Video notes** — When clips are useful, the brief links the moments that matter and explains what changes. A plan labels proposed timings. A finished brief uses observed timestamps.
- **What I would change** — A plausible failure, a concrete improvement and its tradeoff. User choices stay separate from recommendations and open questions.

For example, in a room layout, a desk can fit against a wall and still block a walking route. Compare the same view with the chair in use, then move the desk and check the route again. In an app, a comparison might focus on hierarchy, navigation, feedback or accessibility.

### One example where timing matters

> $imagine Imagine this project. A museum audio guide has a hold-to-restart button. Visitors should be able to cancel by moving away. Show what happens if they move away just before the hold completes.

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

## Install

### ChatGPT plugin

[Imagine-Visual-Briefs-1.1.0.zip](dist/Imagine-Visual-Briefs-1.1.0.zip) · Open the file and choose **Download raw file**.

In ChatGPT on the web, open **Plugins → Add ZIP file** if your account offers that option. Choose the downloaded ZIP and review the contents. In a new chat, select the Imagine skill and describe a project. Uploading a ZIP adds a personal copy. See [OpenAI’s plugin guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) for availability and workspace permissions.

The [manifest](plugin.json) lists the plugin as **Imagine Visual Briefs** in Creativity. It has one opt-in skill and no external server. [Privacy policy](PRIVACY.md) · [Get help](https://github.com/Mi6Sgit/imagine/issues)

### Standalone skill for Codex

Paste this into **Codex**.

```text
$skill-installer skills/imagine from Mi6Sgit/imagine
```

Review the [skill instructions](skills/imagine/SKILL.md) and [optional Python helper](skills/imagine/scripts/prepare.py) before running them. Once installed, try `$imagine a flying car`.

<details>
<summary>Manual installation</summary>

Copy the entire [imagine folder](skills/imagine) to one of these locations.

- For your account, use `~/.agents/skills/imagine`.
- For one project, use `.agents/skills/imagine` in the project root.

Keep the subdirectories intact and avoid overwriting an existing installation. Other clients that support Agent Skills can use the same folder.

</details>

In clients that honor the [invocation policy](skills/imagine/agents/openai.yaml), Imagine runs only when you ask. For ChatGPT, [install the plugin](#chatgpt-plugin) separately or select `@imagine` if it’s already available.

## What you need

- **For media creation**, use an agent with image and video tools, or access to a prototype it can render and record. The skill provides instructions. Your host supplies the tools and controls their permissions and costs.
- **For a later session**, keep the [visual brief](skills/imagine/references/visual-brief.md) and its selected media together somewhere the agent can access. A brief distinguishes your choices from pending recommendations.
- **For automatic frame extraction**, use Python 3.9+ and FFmpeg on your path. The helper uses the Python standard library. The agent can fill out the template manually if needed.

If media creation is unavailable, Imagine should identify the missing deliverables and label substitutes. A storyboard counts only as a storyboard.

## Prepare an existing set of media

Place your selected files in a fresh folder outside this repository. Use only trusted media. Use the stems in [SKILL.md](skills/imagine/SKILL.md), from `01-look` through `07-interaction`. Supported still formats are PNG, JPEG and WebP. Supported clip formats are MP4, MOV and WebM.

For all seven files, run the following from the repository root. Replace the folder path and choose three times in seconds per clip, just before, during and after the event. Each set must increase and stay within the clip.

```sh
python3 skills/imagine/scripts/prepare.py "/path/to/revision" --normal 0.3 2.3 5 --interaction 2.4 2.65 5.65
```

To prepare a smaller set, list the two-digit roles with `--only`. Supply times only for the clips you selected.

```sh
# Three stills only
python3 skills/imagine/scripts/prepare.py "/path/to/diagrams" --only 01 03 05

# A still and one clip, including a reviewed prompt if present
python3 skills/imagine/scripts/prepare.py "/path/to/stand" --only 01 06 --normal 0.2 2.4 5 --prompts
```

For prompt import, save the actual submitted text as a UTF-8 file beside its picture, for example `01-look.prompt.txt`. Remove sensitive details and mark any redactions. The helper reads these files only with `--prompts`. Otherwise fill the prompt or source field in the draft by hand.

The helper checks for duplicate files and decoding errors. It creates a linked `visual-brief.md` draft and three PNG frames per selected clip. Open the visuals, verify the times and replace every instruction in brackets with observations. Use a new revision folder for another run.

## Privacy and testing

Keep private project material outside a public checkout. The helper runs locally. An agent's own connectors, generators and storage providers may process the information you give them. Use synthetic data for examples. See [security and reporting](SECURITY.md).

To run the [tests](tests/test_prepare.py) with Python and FFmpeg installed, run the following command from the repository root. The tests create temporary media.

```sh
python3 -m unittest discover -s tests -v
```

To rebuild the plugin ZIP from the checked-in files, run `python3 tools/package.py` from the repository root. The [packaging script](tools/package.py) includes only the manifest, branding, skill, privacy policy and licenses.

## License

[MIT](LICENSE) © 2026 Mi6Sgit. Keep the copyright and permission notices with copies or substantial portions of the software. The installable folder includes a [copy of the license](skills/imagine/LICENSE).
