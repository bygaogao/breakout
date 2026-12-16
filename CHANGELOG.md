# Release notes

[English guide](README.md)　·　[中文版本记录](CHANGELOG.zh-CN.md)

## [Alpha 01 · v0.1.0-alpha.1](https://github.com/designgaogao-star/breakout/releases/tag/v0.1.0-alpha.1)

First public prerelease. [Skill ZIP](https://github.com/designgaogao-star/breakout/releases/download/v0.1.0-alpha.1/breakout-v0.1.0-alpha.1-skill.zip) · [SHA-256](https://github.com/designgaogao-star/breakout/releases/download/v0.1.0-alpha.1/SHA256SUMS.txt)

![Breakout Alpha 01](assets/release.png)

### What you can do

- Call Breakout in a conversation that has already been through several revisions.
- Check active requirements and unfinished edits before comparing three approaches. Keep the original if it still works.
- Reject the recommendation, combine options or delegate the decision under explicit criteria. Ask for just the result.
- Stay in one chat or explicitly opt into an independent review. Prepare a two-part brief for an outside opinion and choose what to share yourself.

### What changed during testing

An early version treated a pending edit as finished. We moved the check for shared requirements ahead of the choice of route. Both repeat trials preserved the edit. [Read the example](README.md#evidence).

A Codex discovery check found missing display information. Removing an extra policy field restored it in that test. Project and personal copies can coexist. Check the path when names match.

### What is included

The installable [folder](skills/breakout/) contains five files. The project also includes guides in English and simplified Chinese, illustrated replays, [test results](tests/results.md) and an [offline consistency check](tests/check.py). No script is required to use the skill.

### What remains open

Windows desktop selection and dismissal events, cross-version upgrades and real-world time savings remain unverified. Claude Code testing covered command discovery. OpenCode guidance comes from its documentation. See the [client matrix](tests/results.md#clients).

Copyright (c) 2026 GAOGAO. Original materials are available under the [MIT license](LICENSE).
