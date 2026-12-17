# Imagine

**See what your AI thinks you mean before you build it.**

Describe an idea in one sentence. Imagine uses your project and any references you share to show how it could look and work.

**By default, you get five pictures, two short videos and a report in one response.** Tell Imagine what feels off and it revises the parts you want to change.

[Install for ChatGPT or Codex](#install) · [Try an example](#try-it)

## What does “scroll with your eyes” mean?

> **You** — Show me how I could scroll a page with my eyes.

**First preview** — The page keeps moving while you look down. Look back to the middle and it stops.

> **You** — I meant like swiping with a finger. Let me pause to read.

**Revised preview** — Each upward flick of your eyes moves the page once. It stays still while you read.

![Two simulated versions of the same page. Looking down scrolls continuously on the left. Each upward flick scrolls once on the right.](docs/images/eye-scrolling.svg)

Both versions fit the request. Which would you build?

*This animation simulates the gestures. Eye tracking still needs testing on a device.*

## Can’t I just ask my AI to do this?

Yes, if your AI has the right tools. Imagine is a skill, a set of instructions you can reuse. It tells the AI to choose what to show, flag its assumptions and save your feedback with the visuals. You can skip writing a separate prompt for every shot.

## Try it

Select **Imagine** in ChatGPT or start with `$imagine` in Codex. One sentence is enough.

```text
$imagine How could I scroll a page with my eyes?
```

You can also try these ideas.

- **A room** — “Show me if I can still get to the balcony with the desk chair pulled out.”
- **A product** — “Show me how a market stall could fold into a suitcase.”
- **An explanation** — “Why does the line keep growing when the cashier is busy? Show me with a diagram.”

## What you get

- **Five pictures** show the idea, how it works, an alternative, a possible problem and a refinement.
- **Two short videos** show the usual sequence and what changes in a different situation.
- **One [report](skills/imagine/references/visual-brief.md)** links all seven visuals, explains the AI’s assumptions and points to specific moments worth reviewing.

Want less? Ask for “just one diagram” or “a plan only.” To continue later, share the report and media with the same AI or another agent. Try “Keep the swipe, but make it shorter.”

## Install

### ChatGPT plugin

1. Open [Imagine-Visual-Briefs-1.2.0.zip](dist/Imagine-Visual-Briefs-1.2.0.zip) and choose **Download raw file**.
2. In ChatGPT on the web, use **Plugins → Add ZIP file** if available. Select the ZIP and review its contents.
3. Start a new chat, select **Imagine** and describe your idea.

See [OpenAI’s plugin guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) for availability and workspace permissions.

### Standalone skill for Codex

Paste this into **Codex**.

```text
$skill-installer skills/imagine from Mi6Sgit/imagine
```

Then try `$imagine a flying car`. You can [review the instructions](skills/imagine/SKILL.md) or [install manually](docs/guide.md#manual-installation).

## What does a flying car look like?

I typed `@Imagine a flying car`. Here’s how **GPT-6.3 Astra Pro** “imagined” it.

![An orange sports car with four roof-mounted rotors hovering above a seaside landing pad at sunset.](docs/images/flying-car.webp)

*Obviously, this isn’t how I imagined a flying car.*

I never mentioned rotors. The model put four on the roof. **What would you picture?**

## More details

Imagine runs when you ask. Your AI app controls tools, costs and storage. If a tool is missing, Imagine explains what it could make. Keep private files out of public repositories and issues.

[Full example and optional Python helper](docs/guide.md) · [Privacy](PRIVACY.md) · [Security](SECURITY.md) · [Get help](https://github.com/Mi6Sgit/imagine/issues)

## License

[MIT](LICENSE) © 2026 Mi6Sgit. Keep the copyright and permission notices with copies or substantial portions of the software. The installable folder includes a [copy of the license](skills/imagine/LICENSE).
