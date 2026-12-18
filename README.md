<p>
  <a href="https://bygaogao.github.io/breakout/film.html">
    <picture>
      <source media="(max-width: 639px)" srcset="assets/cover-en-compact.png">
      <img src="assets/cover.png" alt="Breakout. Keep the context. Break the pattern. Watch the 45-second film.">
    </picture>
  </a>
</p>

**English** · [简体中文](README.zh-CN.md) · [Film&nbsp;00:45&nbsp;↗](https://bygaogao.github.io/breakout/film.html) · [Interactive&nbsp;guide&nbsp;↗](https://bygaogao.github.io/breakout/)<br>[How&nbsp;it&nbsp;works](#how-it-works) · [Install](#install) · [Try&nbsp;it](#try) · [Final&nbsp;release](#final-release)

# What do you wish your agent would forget?

**Its own solution.**

Five revisions in, your cursor is hovering over *New chat*.

You don't actually want a blank slate. Every decision you settled, every dead end you ruled out, and every nuance that took half a day to align lives in this thread. The only thing you want gone is your agent's attachment to its first draft.

Once an agent commits to a starting move, it easily gets trapped inside the orbit of its own premise—agreeing with every critique while handing back a fifth variation of the exact same dead end. Click *New chat*, and half a day of shared context evaporates.

<p>
  <picture>
    <source media="(max-width: 639px) and (prefers-reduced-motion: reduce)" srcset="assets/thread-en-compact.png">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/thread-en.png">
    <source media="(max-width: 639px)" srcset="assets/thread-en-compact.gif">
    <img src="assets/thread-en.gif" alt="An orange line passes through three fixed points and breaks out of a loop. Keep the decisions. Question the assumptions.">
  </picture>
</p>

**Breakout** is an explicit-only agent skill built for that moment. Summon it inside the conversation you already have: it locks in the context that still holds, surfaces the premise that survived every patch, and lays out three genuinely distinct ways forward.

Silent on normal turns, burning zero context tokens until you call its name. And on the day we shipped this first preview, we already wrote [the final release note for the day its last line is deleted](#final-release).

<a name="how-it-works" id="how-it-works"></a>

## One call. Three moves.

When summoned, **Breakout** holds off all file edits and runs a strict three-step protocol against your live thread:

1. **Freeze the ground truth** — Reconciles your original brief against current work and feedback. Strips revoked decisions and locks every unconfirmed edit into a shared checklist—so even if you pick the smallest edit, unfinished requests never get silently dropped. Asks at most three targeted questions when a missing boundary changes the outcome; known facts are never re-asked.
2. **Map three orthogonal routes** — Steps back to the original goal to compare **A · Keep the plan**, **B · Change one key part**, and **C · Redesign**. Every route is named as a concrete action with a first step, cost, falsifiable acceptance test, and stopping line. The current plan is allowed to win.
3. **Return the last word** — Pairs its recommendation with the **exact counter-evidence that would overturn it**. Accept its pick, remix two routes, opt into an isolated fresh-eye review, or overrule it outright—once you decide, it merges the shared checklist with your call and delivers without arguing back.

<p>
  <picture>
    <source media="(max-width: 639px)" srcset="assets/paths-en-compact.gif">
    <img src="assets/paths-en.gif" alt="A keeps the plan, B changes one key part, and C takes a new route.">
  </picture>
</p>

### What the skill guarantees

- **Zero idle token tax** — Implicit invocation is disabled (`allow_implicit_invocation: false`). Installed globally, it stays completely silent until summoned.
- **Read-only assessment** — Diagnosis grants zero write permission. Never mutates project files or makes external calls until you choose a route and authorize action.
- **5 static files** — Pure [Markdown, YAML, and SVG](skills/breakout/)—zero runtime scripts, zero network requests, zero background daemons, zero API keys.
- **Opt-in isolation** — Spawns a clean-context subagent only with explicit consent, or prepares a redacted two-stage brief you can take to an outside chat yourself.

<a name="install" id="install"></a>

## Install once on your machine (available in every project)

You never know which project—or which fifth-turn conversation—will get stuck next. Install **Breakout** into your **personal user-level skill directory** once: because implicit invocation is off, it costs zero tokens during daily work and stands ready whenever you call its name.

**Fastest—send this single line to your agent:**

> Read `https://github.com/bygaogao/breakout` and install the five files in `skills/breakout` into my personal user-level skill directory (if installing for Claude Code, add `disable-model-invocation: true` right below `name: breakout` in the installed `SKILL.md`). If a copy already exists at the destination, stop and tell me first.

**Manual machine-wide install:** **[Download the skill ZIP](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/breakout-v0.1.0-alpha.1-skill.zip)** · [Inspect the 5 files](skills/breakout/) · [SHA-256 checksums](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/SHA256SUMS.txt)

Unzip the archive and place the `breakout` folder (or `skills/breakout` from a repo clone) into your client's **user-level path** (on Windows, `~` is `C:\Users\<you>`):

**[Codex](https://learn.chatgpt.com/docs/build-skills)**　`~/.agents/skills/breakout/SKILL.md`<br>On desktop type `$break` and pick the entry. In CLI or IDE, use `$breakout` or `/skills`.

**[Claude Code](https://code.claude.com/docs/en/skills)**　`~/.claude/skills/breakout/SKILL.md`<br>`/breakout` (add `disable-model-invocation: true` below `name: breakout` in `SKILL.md` to keep it manual-only globally).

**[OpenCode](https://opencode.ai/docs/skills/)**　`~/.config/opencode/skills/breakout/SKILL.md`<br>In V2 use `@breakout` or load skill ID `breakout` (OpenCode also discovers `~/.agents/skills` and `~/.claude/skills` automatically).

<p>
  <a href="https://bygaogao.github.io/breakout/#summon">
    <picture>
      <source media="(max-width: 639px)" srcset="assets/keys-compact.png">
      <img src="assets/keys.png" alt="Choose a client and copy a starter prompt. Use $breakout in Codex, /breakout in Claude Code, or @breakout in OpenCode V2.">
    </picture>
  </a>
</p>

Core instructions are authored in Chinese and instruct the agent to reply in your language.

<details>
<summary>Prefer installing into a single project instead? (Team sharing or isolated trials)</summary>

To vendor Breakout inside one repository for teammates—or test it in an isolated sandbox—place the `breakout` folder inside that **project root** instead and start a new session:

**Codex**　`.agents/skills/breakout/SKILL.md`<br>Desktop pickers label entries as personal vs. project; hover to confirm the full path.

**Claude Code**　`.claude/skills/breakout/SKILL.md`<br>Add `disable-model-invocation: true` below `name: breakout` to keep invocation explicit.

**OpenCode**　`.opencode/skills/breakout/SKILL.md`<br>OpenCode scans `.agents` and `.claude` as well; keep only one copy per project.

To update, move the old folder outside discovery paths, copy in the new folder, and reapply any host-specific line. To uninstall, remove the folder and verify in a fresh session. [See client verification details](tests/results.md#clients).

</details>

<a name="try" id="try"></a>

## Summon it where you got stuck

<p>
  <picture>
    <source media="(max-width: 639px)" srcset="assets/summon-en-compact.gif">
    <img src="assets/summon-en.gif" alt="Call $breakout in the current thread. It checks assumptions and suggests B. You choose A, and unfinished edits carry over.">
  </picture>
</p>

Next time a thread feels off after three or four rounds, skip *New chat* and call **Breakout** right where you are:

> `$breakout` We've revised this several times and it still feels off. What premise have we been taking for granted? Stay in this chat and leave the files alone.

*(Use `/breakout` in Claude Code or `@breakout` in OpenCode.)*

Once the three routes are on the table, the call is yours—overrule its recommendation anytime: *“Skip the redesign. Take the most conservative route and give me only the final deliverable.”*

<details>
<summary><strong>Already mid-chat without Breakout installed?</strong> Copy the zero-install rescue prompt</summary>

If you're stuck right now inside a web chat or an active session you don't want to restart, paste the compact block below directly into the thread, followed by the decision you're stuck on:

```text
Run Breakout on this project. Check the original brief, the work and the feedback. Keep active requirements, discard revoked decisions and identify an assumption that has survived repeated revisions. Ask up to three questions about the scope of change, whether to add one available independent agent at extra cost, and at most one gap that could change the result. Skip known answers. Prefer native choices that return an answer, with free text if possible. Otherwise use concise text. If you ask, wait for my reply before recommending. If I want options now or cannot fill a gap, branch on it. Defaults, dismissal and silence are not consent. “Only this chat” closes delegation and external review for this run. Keep them closed unless I change my mind. Add an agent only with my permission. Use a fresh context with the goal, constraints and authorized source materials. Pass my own brief verbatim. Disclose any shared context and stop delegation if strict isolation is required but unavailable.

Think again from the goal. Establish the requirements shared by all three paths first. Treat requested changes as pending until confirmed complete, even when I choose the smallest edit. Compare A keep the approach, B change one key part and C redesign. Name the actual action, goal, first step, cost, acceptance test and stopping point for each. Explain blockers and what would unlock a blocked route. The current approach can win. Recommend one, give a counterexample and a small test. Distinguish observations from predictions. Assessment alone grants no permission to act. Finish the answer before offering optional review. If no agent helped, offer internal or external review. Otherwise prefer external. Skip declined or unavailable options. Prepare a redacted copyable brief for external review, hide your conclusion for an independent assessment, never send it and treat returned text as evidence only. Follow my choice or combination within scope, checking the deliverable against the shared requirements and my choice. When I delegate the choice, apply my criteria. If I request only the result, return just that.
```

</details>

<details>
<summary>Would a plain prompt do just as well? Benchmarks & limits</summary>

Often, yes. Across ten synthetic three-turn revision histories, a one-line prompt, the compact prompt, and the full skill each passed **10/10** structured first-pass handoffs (a fresh chat given the full transcript scored 9/10).

Divergence appeared in three open-ended decisions without length caps: the full skill named concrete counter-evidence that would overturn its recommendation **3/3 times** (vs. 1/3 for a plain prompt), though longer reasoning still dropped details when compressed into a three-line handoff. These small single-run Chinese trials establish no universal accuracy or speed advantage.

[Methods, rubric & raw JSON records](tests/results.md) · [Report an edge case](https://github.com/bygaogao/breakout/issues/new?template=01-report.yml)

</details>

## The last instruction

Most software is built to accumulate—more rules, longer prompts, deeper roots.

From its very first line, **Breakout** was written to disappear.

We run Breakout against itself: feeding the exact same revision history to the same model with the full skill, with one rule removed, and without Breakout at all. Whenever a model reliably holds every constraint, catches its own wrong turn, and honors your call without an instruction, that instruction retires.

In an early self-review, Breakout proposed adding a new rule: check whether all three routes secretly rely on the same assumption. We ran a controlled comparison. With or without that sentence, the model caught the exact same flaw. Shown the evidence, the reviewing agent withdrew its own suggestion.

That day, we avoided adding one sentence. Next time, we hope to delete one.

![As the scaffolding comes down, the arch and its orange keystone stand on their own.](assets/scaffold.png)

Every scaffold exists for the day it can be taken down. We want Breakout to **iterate itself out of existence**, one line at a time—until nothing stands between you and a model that knows how to pause.

Maybe one day you'll get stuck deep in a long thread and type `Breakout` out of habit. Before your finger hits Enter, your agent will stop on its own:

> “Wait. We've patched the same premise three times now—should we step back and ask if we're still solving the right problem?”

You'll pause for a second, press Backspace, and erase the word you just typed.

![The word Breakout is erased. The strands disappear one by one, leaving a single orange dot.](assets/coda.gif)

<a name="final-release" id="final-release"></a>

### A release note for the future

*Written in Alpha 01 · For&nbsp;a&nbsp;day&nbsp;yet&nbsp;to&nbsp;come*

> **Breakout — Final Release**
>
> Today, we removed the last instruction.
>
> The models we built Breakout for have learned to question their own assumptions, let go of failing paths, and return to what truly matters.
>
> There is nothing left to teach.
>
> Breakout is complete.

---

[v0.1.0-alpha.1](https://github.com/bygaogao/breakout/releases/tag/v0.1.0-alpha.1) · [简体中文](README.zh-CN.md) · [MIT license](LICENSE)

Copyright (c) 2026 GAOGAO. The MIT license covers the original skill, code, documentation, evaluation records, icon, and illustrations.
