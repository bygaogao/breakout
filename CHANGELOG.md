# Release notes

[English guide](README.md)　·　[中文版本记录](CHANGELOG.zh-CN.md)

## [Alpha 02 · v0.1.0-alpha.2](https://github.com/bygaogao/breakout/releases/tag/v0.1.0-alpha.2)

**Change your mind. Keep the details.**　2026-12-26 · [Skill ZIP](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.2/breakout-v0.1.0-alpha.2-skill.zip) · [SHA-256](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.2/SHA256SUMS.txt)

![Breakout Alpha 02. An orange line holds its course through a bundle of diverging strands.](assets/release.png)

- Ask for a single assumption, compare three routes in four lines, or go straight to a handoff once you have chosen.
- Short handoffs go back to your words for quantities, deadlines, conditions and exceptions. A one-line correction is checked against the preceding draft. [Results and misses](tests/handoff.md)
- The [interactive guide](https://bygaogao.github.io/breakout/#summon) now offers three prompts, a separate upgrade option and a shorter two-paragraph fallback for a chat without the skill.
- The Codex icon and explicit invocation policy stay in place. The guides now describe client-specific loading behavior.

<a name="upgrade" id="upgrade"></a>

### Upgrade and rollback

[Copy an upgrade prompt](https://bygaogao.github.io/breakout/#install/codex/update) or follow these steps.

1. Check the active source and the five installed files. Resolve duplicates, local edits and links first.
2. Back up the old folder outside all skill discovery paths. Put the complete new `breakout` folder in its place. Preserve any [manual invocation setting](README.md#install) used by your client.
3. Check the source, path and command in a fresh session. To roll back, move the new folder out, restore the old one at its original path and check again.

Python is optional. Maintainers can run `python -B tests/check.py` from the repository root and `python -B tests/package_skill.py ../dist` to reproduce the ZIP and checksum in an empty directory outside the checkout.

## [Alpha 01 · v0.1.0-alpha.1](https://github.com/bygaogao/breakout/releases/tag/v0.1.0-alpha.1)

First public prerelease. [Skill ZIP](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/breakout-v0.1.0-alpha.1-skill.zip) · [SHA-256](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/SHA256SUMS.txt)

![Breakout Alpha 01](https://raw.githubusercontent.com/bygaogao/breakout/v0.1.0-alpha.1/assets/release.png)

### What you can do

- Call Breakout in a conversation that has already been through several revisions.
- Check active requirements and unfinished edits before comparing three approaches. Keep the original if it still works.
- Reject the recommendation, combine options or delegate the decision under explicit criteria. Ask for just the result.
- Stay in one chat or explicitly opt into an independent review. Prepare a two-part brief for an outside opinion and choose what to share yourself.

### What changed during testing

Breakout checks shared requirements before comparing routes. A requested edit stays on the list until its completion is confirmed, including when you choose the smallest change. [Read the protocol](README.md#how-it-works).

A Codex discovery check found missing display information. Removing an extra policy field restored it in that test. Project and personal copies can coexist. Check the path when names match.

### What is included

The installable [folder](skills/breakout/) contains five files. The project also includes guides in English and simplified Chinese, a [four-part interactive guide](https://bygaogao.github.io/breakout/), [test results](tests/results.md) and an [offline consistency check](tests/check.py). No script is required to use the skill.

### What remains open

Windows desktop selection and dismissal events, cross-version upgrades and real-world time savings remain unverified. Claude Code testing covered command discovery. OpenCode guidance comes from its documentation. See the [client matrix](tests/results.md#clients).

Copyright (c) 2026 GAOGAO. Original materials are available under the [MIT license](LICENSE).
