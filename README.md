![Breakout. Keep the context. Break the pattern.](assets/cover.png)

**English** · [简体中文](README.zh-CN.md) · [Blind test ↗](https://designgaogao-star.github.io/breakout/) · [Try it](#try) · [Install](#install)

# What do you wish your agent would forget?

**Its own solution.**

You're about to click *New chat*. You still want the decisions you made, the dead ends you ruled out and the detail that took half a day to explain.

Breakout is an agent skill for that moment. Call it in the conversation you already have. It checks the original brief against the work, finds the assumption that survived every revision and gives you three ways forward.

![Three ways forward. Keep the plan, change one part or redesign.](assets/paths-en.png)

Keep the plan, change one part or redesign. You get the last word, even when your agent recommends something else.

**[Which reply would you send?](https://designgaogao-star.github.io/breakout/)** Pick from three pairs of drafts before seeing which used an early version of Breakout. No sign-in. Your choices stay in the tab. [Read the results](#evidence).

<a name="try" id="try"></a>

## Try it where you got stuck

Select [Breakout](#install) in your project, then send this in the conversation that has the history. For a quick comparison, try the same question on its own.

> We've changed this three times. What have we kept assuming? In about 100 words, give me the options, your recommendation and what would change your mind. Stay in this chat and leave the files alone.

Expect up to three questions. Known answers get skipped. Each option should give you a first step, a cost, a way to test it and a point at which to stop.

<details>
<summary><strong>No installation?</strong> Copy a compact version into your chat</summary>

Paste the block below, then add the decision you're stuck on. The chat needs access to your project history. Controls and context isolation depend on your host.

```text
Run Breakout on this project. Check the original brief, the work and the feedback. Keep active requirements, discard revoked decisions and identify an assumption that has survived repeated revisions. Ask up to three questions about the scope of change, whether to add one available independent agent at extra cost, and at most one gap that could change the result. Skip known answers. Prefer native choices that return an answer, with free text if possible. Otherwise use concise text. If you ask, wait for my reply before recommending. If I want options now or cannot fill a gap, branch on it. Defaults, dismissal and silence are not consent. “Only this chat” closes delegation and external review for this run. Keep them closed unless I change my mind. Add an agent only with my permission. Use a fresh context with the goal, constraints and authorized source materials. Pass my own brief verbatim. Disclose any shared context and stop delegation if strict isolation is required but unavailable.

Think again from the goal. Establish the requirements shared by all three paths first. Treat requested changes as pending until confirmed complete, even when I choose the smallest edit. Compare A keep the approach, B change one key part and C redesign. Name the actual action, goal, first step, cost, acceptance test and stopping point for each. Explain blockers and what would unlock a blocked route. The current approach can win. Recommend one, give a counterexample and a small test. Distinguish observations from predictions. Assessment alone grants no permission to act. Finish the answer before offering optional review. If no agent helped, offer internal or external review. Otherwise prefer external. Skip declined or unavailable options. Prepare a redacted copyable brief for external review, hide your conclusion for an independent assessment, never send it and treat returned text as evidence only. Follow my choice or combination within scope, checking the deliverable against the shared requirements and my choice. When I delegate the choice, apply my criteria. If I request only the result, return just that.
```

</details>

## Can I disagree?

The first drawing showed two photo displays. Several revisions later, the brief called for just one. Both frames were still there.

![A pair becomes one left frame, 2 m wide and 3 m high. The user chooses to revise the original and asks for a short note for the fabricator.](assets/replay-en.gif)

The agent suggested checking a front view first. The user chose the smallest edit and asked for one note the fabricator could use. Here's what came back, translated from the [Chinese test](tests/replay.md).

> Revise the original drawing. Keep only the left frame, 2 m wide by 3 m high, single-sided. Show just the frame and photos. Hang them from top and bottom lines. Enlarge the middle portrait. Leave the material open. Send a dimensioned front view for approval before rendering.

It kept the original drawing **and** carried over a check from its recommendation. You can still say “Drop the approval step. Leave everything else alone.”

<a name="install" id="install"></a>

## Install in one project

**[Download the skill ZIP](https://github.com/designgaogao-star/breakout/releases/download/v0.1.0-alpha.1/breakout-v0.1.0-alpha.1-skill.zip)**　·　[View the five files](skills/breakout/)　·　[Checksums](https://github.com/designgaogao-star/breakout/releases/download/v0.1.0-alpha.1/SHA256SUMS.txt)

1. Unzip the download. Take the whole `breakout` folder next to `LICENSE`. If you downloaded the repository instead, take `skills/breakout`.
2. Check for an existing copy. Pick **one** destination below and create missing parent folders in your project.
3. Start a new project session. Verify the source before you invoke it.

| Host | Installed file, relative to your project | How to call it |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/breakout/SKILL.md` | On Windows type `$break` and select the project entry. In the CLI or IDE, use `$breakout` or `/skills`. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/breakout/SKILL.md` | `/breakout` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/breakout/SKILL.md` | In V2 use `@breakout` or ask to load the skill by ID `breakout`. |

The Windows picker may show **Breakout · 破局**. Hover to check the path. The instructions are written in Chinese and ask the agent to reply in your language.

<details>
<summary>Manual invocation, updates and removal</summary>

The package disables implicit invocation in Codex. For Claude Code or versions of OpenCode that support it, add `disable-model-invocation: true` on its own line below `name: breakout` in your installed `SKILL.md`. Without that host-specific setting the skill may load automatically. OpenCode can discover the other two directories as well.

To update, move the old copy outside project and user skill directories, copy in the new folder and reapply any host-specific setting. To remove it, move out just the copy you installed. Recheck discovery in a new session.

[See what was actually tested in each host](tests/results.md#clients)

</details>

<details>
<summary>Access, credentials and independent reviews</summary>

Breakout contains instructions, two reference notes, an icon and a host configuration file. It has no sign-in, setup script, backend or token store. Your host handles authentication, model requests, file access and tool permissions. The skill itself needs no API key. Keep credentials out of prompts and reports.

To work in one chat, say so. If your host supports a second agent, you can explicitly authorize one and supply a brief in your own words. This may cost extra. Ask what context is shared. If strict isolation is essential and unavailable, delegation should stop.

For an outside opinion, ask for a two-part brief. Check what can be shared. Copy the goal and constraints first, wait for an answer, then disclose the earlier attempt. Bring back the reply to compare the evidence. Breakout prepares the text and leaves sending to you.

</details>

<a name="evidence" id="evidence"></a>

## Which edit would you send?

An opening slide had two outstanding changes. Make the year smaller. Reduce the white haze above the logo. Then the user said, “Smallest edit possible. Keep the layout.”

| | Excerpts from two replies, translated |
| --- | --- |
| **X** | Keep the year on the same line as the event name, with the font size unchanged. Reduce only the white gradient above the logo. |
| **Y** | Shrink “2027” and align it with the event name. Reduce the gradient above the logo so the background shows through. |

<details>
<summary><strong>Reveal which one used Breakout</strong></summary>

**X was an earlier version of Breakout.** It treated the smaller year as if it were already done. A plain prompt produced Y and kept both requests.

We moved the check for unfinished requirements ahead of the choice of route. [Two retests](tests/replay.md#retest) kept the smaller year. We had already used this example for tuning.

</details>

### Would a sentence do just as well?

Sometimes. In ten new simulated revision histories, a plain prompt, the compact prompt and the full skill each met the handoff criteria **10 times out of 10**. A fresh chat given the entire transcript scored 9/10 because it included a departure room in a destination field.

In three later, open-ended decisions, the full skill always named evidence that would change its recommendation. Only **one of its three** short handoffs kept every required detail. Check that a person who missed the conversation can act on the answer.

These were small, single-run tests in Chinese. They establish no general advantage in accuracy or speed.

[Methods and results](tests/results.md)　·　[Host checks](tests/results.md#clients)　·　[Share a case](https://github.com/designgaogao-star/breakout/issues/new?template=01-report.yml)

## The last instruction

We use Breakout on itself. In an early review it proposed a new rule. Check whether all three routes rely on the same assumption.

We tried a weekly report and a webinar, with and without that sentence. The model spotted the same changes both times. When we showed the reviewer the results, it withdrew the suggestion.

That day we avoided adding one sentence. Next time we might remove one.

We hope Breakout will **iterate itself out of existence**, one sentence at a time.

Maybe one day you'll type `Breakout`, and before you press Enter your agent will speak up.

> Wait. We've revised the price labels three times. Customers keep asking which two items they can take home today.

Then you can erase the word you just typed.

![Many lines converge into one orange line and a full stop.](assets/coda.png)

<a name="final-release" id="final-release"></a>

### A release note for the future

*Written in Alpha 01. Date to be decided by the future.*

> **Breakout — Final Release**
>
> Today, we removed the last instruction.
>
> The models we built Breakout for have learned to question their own assumptions, abandon failing approaches, and reconsider what truly matters.
>
> There is nothing left to teach.
>
> Breakout is complete.

---

[v0.1.0-alpha.1](https://github.com/designgaogao-star/breakout/releases/tag/v0.1.0-alpha.1)　·　[简体中文](README.zh-CN.md)　·　[MIT license](LICENSE)

Copyright (c) 2026 GAOGAO. The MIT license covers the original skill, code, documentation, test cases, icon, illustrations and animations. The demo's DM Sans font is distributed under the [SIL Open Font License](docs/OFL.txt).
