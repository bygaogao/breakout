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

**Breakout** is an agent skill for that moment. Call it in the thread you already have. Keep the decisions you made together and question the one assumption that survived five rounds of edits.

**Alpha 02 · Change your mind. Keep the details.** Ask for one assumption or three ways forward. When you pick a route, Breakout goes back to your words for the details someone else will need, even in a three-line handoff.

[Pick a prompt for your thread ↗](https://bygaogao.github.io/breakout/#summon) · [What's new](CHANGELOG.md) · [A release note for the future](#final-release)

<a name="how-it-works" id="how-it-works"></a>

## One call. Three moves.

**Breakout** pauses before editing. Walk through all three moves or start at the one you need.

1. **Check the brief.** Compare your words with the work. Separate decisions that stand, decisions you withdrew and edits still owed. Ask at most three questions, only when an answer could change the call.
2. **Compare three routes.** **A · Keep the plan**, **B · Change one key step**, or **C · Redesign**. Each route gets a first move, a cost, a test and a stopping point. The original can win.
3. **Make the call.** See a recommendation and **what would overturn it**. Reject it, mix routes or delegate the choice. Short handoffs make room for quantities, deadlines and exceptions before explanations. A one-line correction leaves the other lines alone.

<p>
  <picture>
    <source media="(max-width: 639px)" srcset="assets/paths-en-compact.gif">
    <img src="assets/paths-en.gif" alt="A keeps the plan, B changes one key part, and C takes a new route.">
  </picture>
</p>

### What gets installed

- **Explicit in Codex.** Implicit invocation is off. Other clients may load a skill description. See the manual invocation settings below.
- **You control the scope.** An assessment grants no permission to edit files, send anything or add a reviewer. Ask for a redacted brief if you want to take it elsewhere yourself.
- **[Five static files](skills/breakout/).** The [Codex icon](skills/breakout/assets/icon.svg) travels with the skill. There are no scripts, background services or extra keys in the package.

<a name="install" id="install"></a>

## Install once for all your projects

**First time? Send this to your agent.** For a team repository or an isolated trial, see the single-project option below.

> Install all five files in skills/breakout from v0.1.0-alpha.2 at https://github.com/bygaogao/breakout in my personal skills directory. If you find an existing copy, stop and tell me. For Claude Code or OpenCode V2, add disable-model-invocation: true below name: breakout in the installed SKILL.md. Verify the path and how to invoke it.

**Already on Alpha 01?** [Copy the upgrade prompt ↗](https://bygaogao.github.io/breakout/#install/codex/update) · [Manual upgrade and rollback](CHANGELOG.md#upgrade)

**Manual install** **[Download the skill ZIP](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.2/breakout-v0.1.0-alpha.2-skill.zip)** · [Inspect the 5 files](skills/breakout/) · [SHA-256 checksums](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.2/SHA256SUMS.txt)

Unzip the archive and place the `breakout` folder (or `skills/breakout` from a repo clone) into your client's **user-level path** (on Windows, `~` is `C:\Users\<you>`):

**[Codex](https://developers.openai.com/codex/skills/)**　`~/.agents/skills/breakout/SKILL.md`<br>On desktop type `$break` and pick the entry. In CLI or IDE, use `$breakout` or `/skills`.

**[Claude Code](https://code.claude.com/docs/en/skills)**　`~/.claude/skills/breakout/SKILL.md`<br>`/breakout` (add `disable-model-invocation: true` below `name: breakout` in `SKILL.md` to keep it manual-only globally).

**[OpenCode](https://opencode.ai/docs/skills/)**　`~/.config/opencode/skills/breakout/SKILL.md`<br>In V2 use `@breakout` or load skill ID `breakout`. OpenCode can also find copies in `~/.agents/skills` and `~/.claude/skills`. Add `disable-model-invocation: true` to the installed frontmatter for manual use.

<p>
  <a href="https://bygaogao.github.io/breakout/#summon">
    <picture>
      <source media="(max-width: 639px)" srcset="assets/keys-compact.png">
      <img src="assets/keys.png" alt="Choose a client and copy a starter prompt. Use $breakout in Codex, /breakout in Claude Code, or @breakout in OpenCode V2.">
    </picture>
  </a>
</p>

The instructions are written in Chinese and ask the agent to reply in your language. Copy the entire folder to keep the review guides, Codex icon and invocation settings.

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

**Find one assumption**

> `$breakout` What assumption has survived every revision? Give me just one, the evidence behind it and the cheapest way to test it. Stay in this chat and leave files alone.

**Compare three routes**

> `$breakout` Give me four lines. First, name an assumption we keep making and the evidence. Then give one route per line. Mark your pick and what would change it. Stay in this chat and leave files alone.

**Get a three-line handoff**

> `$breakout` Take the smallest viable change. Keep the requirements that still apply. Give me just three lines someone can use without this chat. One each for the goal, the action and the acceptance test. Stay in this chat and leave files alone.

[Choose a client and copy a prompt ↗](https://bygaogao.github.io/breakout/#summon) · Use `/breakout` in Claude Code or `@breakout` in OpenCode V2.

<details>
<summary><strong>Already mid-chat without Breakout installed?</strong> Copy the zero-install rescue prompt</summary>

If you're stuck right now inside a web chat or an active session you don't want to restart, paste the compact block below directly into the thread, followed by the decision you're stuck on:

```text
Check my words against the current work. Separate active requirements, withdrawn decisions and unfinished edits. Identify one assumption that survived every revision and give the evidence. Ask up to three questions only if an unknown would change the decision, then wait for my reply. Stay in this chat. Leave files alone and send nothing outside it.

Compare keeping the plan, changing one key step and redesigning. Give an action, cost and test for each. Recommend one and say what evidence would change your mind. The original can win. Follow my choice. When drafting, recover quantities, deadlines, conditions and exceptions from my original words. Cut explanation first. If I change one thing, preserve the rest verbatim.
```

</details>

<details>
<summary>Would a plain prompt do just as well? Benchmarks & limits</summary>

[See the Alpha 02 handoff trials](tests/handoff.md). The figures below refer to **Alpha 01**.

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

[Release notes](CHANGELOG.md) · [简体中文](README.zh-CN.md) · [MIT license](LICENSE)

Copyright (c) 2026 GAOGAO. The MIT license covers the original skill, code, documentation, evaluation records, icon, and illustrations.
