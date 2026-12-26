# How much does Breakout add?

**Alpha 01 archive.** These scores belong to the first release. [Read the follow-up handoff trials](handoff.md).

[English guide](../README.md)　·　[中文对照结果](comparison.md)　·　[中文客户端记录](hosts.md)

**A short prompt was enough for many of these tasks.** The more interesting question was what happened when the user rejected the recommendation or needed a colleague to act on a short answer.

## Ten revision histories

Each condition saw the same ten synthetic Chinese tasks. We checked whether the first handoff met all four prewritten requirements for its task.

| Input | Ready on first delivery | Requirements met | Key assumption and useful test | Condition to stop or reconsider |
| --- | ---: | ---: | ---: | ---: |
| A · Plain prompt in context | 10/10 | 40/40 | 10/10 | 2/10 |
| B · Plain prompt with a pasted transcript in a new chat | 9/10 | 39/40 | 9/10 | 1/10 |
| C · Compact Chinese prompt in context | 10/10 | 40/40 | 10/10 | 2/10 |
| D · Full skill in context | 10/10 | 40/40 | 10/10 | 4/10 |

The one strict handoff miss in B wrote “Blue room → Red room” where the destination field expected “Red room”. If the extra origin is acceptable, all four methods scored 10/10. In a podcast task, B also checked one position where the rubric called for multiple positions.

### How the comparison worked

- On 16 December 2026 UTC, Codex CLI 0.178.0-alpha.5 on Windows ran `gpt-6.3-astra` with medium reasoning. Each trial ran once in its own temporary context, without outside tools or additional agents.
- We wrote the three-exchange histories and four requirements for each task before running the comparison. A, C and D received alternating messages. B received the complete transcript in one message. This preserves details a person might lose when recounting a project from memory.
- The baseline asked the model to revisit the goal, check the current solution and make an evidence-based decision that could favor the original. C used the exact [Alpha 01 copy block](https://github.com/bygaogao/breakout/blob/v0.1.0-alpha.1/README.zh-CN.md#try). D used an explicit skill input. The returned user message identified the project skill in all ten D trials.
- The initial decision had a 320-character limit. The next message requested the same handoff across conditions. A further standard correction was tried on the single strict miss.
- Outputs were shuffled by task and judged before the initial decisions. The coordinating conversation did the grading. Style could reveal the condition. The saved judgments are open to inspection.
- Request timings exclude reading, restating the brief and performing the actual work. Caching and run-to-run variation matter. These data cannot establish a speedup.

[Ten tasks, answers, rubric scores and usage data in Chinese](evidence/replay-10.json)

In task 02 the same interface label is rendered as “统计页” in the brief and three answers. These four substitutions are the only edits. Scores and usage are unchanged. The [original Alpha 01 record](https://github.com/bygaogao/breakout/blob/v0.1.0-alpha.1/tests/evidence/replay-10.json) is available for verbatim comparison.

<a name="open-cases" id="open-cases"></a>

## Three open decisions

For a second experiment, we removed the initial length cap. Each method handled a recorder checkout, a pair of identically named files and a printmaking class. The user then asked for a three-line handoff followed by a title-only edit.

| Input | Named evidence that would change the recommendation | All handoff requirements met | Changed only the title | Median length of first answer |
| --- | ---: | ---: | ---: | ---: |
| A · Plain prompt | 1/3 | 1/3 | 3/3 | 1,343 |
| B · Fresh chat | 2/3 | 1/3 | 3/3 | 1,942 |
| C · Compact prompt | 3/3 | 2/3 | 3/3 | 3,338 |
| D · Full skill | 3/3 | 1/3 | 3/3 | 1,717 |

Every method offered workable alternatives. All four omitted the 30-minute checkout period from the recorder handoff. Only the compact version preserved both the identical opening frame and a comparison of wrong-file selections. Every method scheduled the printmaking class correctly.

The [shorter Chinese starter used in the experiment](comparison.md#quick-check) was then tried with D on **the same three cases**. The median fell to 304 raw characters, including spaces, line breaks and formatting. Only one response stayed within a strict 300-character limit. All three named evidence for reconsideration. The recorder duration still went missing. The English wording was not tested here.

[Open decisions, returned answers and starter retest](evidence/open-3.json)

<a name="clients" id="clients"></a>

## Client checks

**Alpha 01 file update · 26 December 2026.** On Windows with Codex CLI 0.180.0-alpha.5.1, enabled project entries went 0 → 1 → 1 → 1 → 0 across installation, upgrade, rollback and removal with a separate personal copy present. Each installed version matched its five source files, expected path, prompt and icon metadata. [Test procedure in Chinese](hosts.md). The table below records the earlier Alpha 01 checks.

| Environment | Observed | Still open |
| --- | --- | --- |
| Windows 11 · Codex desktop | Project entry visible. One matching project entry after replacement, project path visible on hover, entry gone after removal. A separate text trial read the project skill, followed a different choice and preserved two lines on a title-only edit. | Native selection, dismissal events and proof of injection from a picker click. |
| Windows · Codex CLI 0.178.0-alpha.5 | Project discovery checked against an empty control. Explicit skill input verified in the comparison. | Long-running projects and cross-version upgrades. |
| Linux · Codex CLI 0.172.0-alpha.2 | Discovery count before install, after install, after same-version replacement and after removal was 0 → 1 → 1 → 0. With a same-name user copy it was 1 → 2 → 2 → 1. | Offline check only. |
| Windows · Claude Code 2.1.296 | Normal-mode project command counts were 0 → 1 → 1 → 0 across install, manual-only configuration and removal. Bare and restricted command lists omitted the entry. | No model turn. |
| OpenCode V2 | Installation and explicit use checked against the [documentation](https://opencode.ai/docs/skills/). | No local trial. |

These checks do not establish real-world project outcomes. No production systems were used. The skill can prepare a review brief. No outside reviewer or extra agent participated in these comparisons.

## Check the records

From the repository root, with Python 3.9 or newer, run the following command.

```sh
python -B tests/check.py
```

This reads the saved scores and checks the skill, guides and local links. It uses only the standard library and makes no network or model requests. The script cannot rejudge semantics. To repeat the experiment, set aside the answers and scores, run fresh conversations under each condition and judge the deliverables before revealing the source.
