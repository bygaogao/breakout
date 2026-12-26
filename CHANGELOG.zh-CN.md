# 版本记录

[中文首页](README.zh-CN.md)　·　[英文版](CHANGELOG.md)

## [Alpha 01 · 留住来路，破开定式。](https://github.com/bygaogao/breakout/releases/tag/v0.1.0-alpha.1)

![Breakout Alpha 01](assets/release.png)

### 2026-12-26 · 文件更新

[下载当前技能包](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/breakout-skill-20261226.zip) · [SHA-256](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/breakout-skill-20261226.sha256)

- 只想找前提，就给一个前提、证据和验证办法。已经选定就接着交付。需要比较时，默认口令用四行摆出前提和三条路。
- 短交付回到原话，先放进数量、时限、触发条件和例外。只改一处时，对照上一版核对其他文字。[实测结果与失败记录](tests/handoff.md#zh)
- [双语交互页](https://bygaogao.github.io/breakout/zh.html#summon)增加三种用途和独立的更新入口。免安装简版缩为只用当前对话的两段提示。
- Codex 沿用专属图标和显式调用。其他客户端按各自方式加载，取消跨客户端的零消耗承诺。

<a name="upgrade" id="upgrade"></a>

### 更新与回退

[复制更新口令](https://bygaogao.github.io/breakout/zh.html#install/codex/update)，或按以下顺序手动操作。

1. 确认当前生效的是个人版还是项目版。先核对来源和原有文件，内容相同就无需更新。存在多份、本地改动或链接时，先理清差异。
2. 将旧文件夹移到所有技能目录以外。把新包的整个 `breakout` 文件夹放回原位。保留原先客户端的手动调用设置，详见[安装说明](README.zh-CN.md#install)。
3. 打开新会话，核对来源、路径和唤醒口令。Codex 的默认提示包含「只写四行」。如需回退，移出新版后把旧文件夹放回同一位置，再检查一次。

使用技能无需 Python。维护者可在仓库根目录运行 `python -B tests/check.py` 校验，运行 `python -B tests/package_skill.py ../dist` 在仓库外的空目录生成压缩包和校验值。

### 2026-12-16 · 首次发布

[首发存档](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/breakout-v0.1.0-alpha.1-skill.zip) · [首发校验值](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/SHA256SUMS.txt)

首个公开预览版 · 2026 年 12 月 16 日（协调世界时）完成本轮对照

### 给使用者

在一段返工多次的对话里点名使用 Breakout。它先核对仍有效的目标和未完成的修改，再比较延续、局部调整和重新设计。你可以选择其他可行方案，也可以授权它直接交付。需要时再增加独立复核。

安装包包含五个静态文件。双语首页和[交互单页](https://bygaogao.github.io/breakout/zh.html)介绍工作契约、安装与唤醒方式，并收录预写的终版说明。另附 Windows 实测边界和[模拟对照结果](tests/comparison.md)。[MIT 许可](LICENSE)覆盖本项目原创内容，© 2026 GAOGAO。

### 本次修订

- 发现同名技能时区分项目和个人来源。以 Linux Codex CLI 0.172.0-alpha.2 离线试跑，旧包显示名称、图标等字段缺失，删除额外的 `policy.products` 列表后恢复。Windows 桌面端已观察到项目来源和路径，详见[客户端检查](tests/hosts.md)。
- 区分 [Codex](https://learn.chatgpt.com/docs/build-skills)、[Claude Code](https://code.claude.com/docs/en/skills) 和 [OpenCode](https://opencode.ai/docs/skills/) 的显式入口和自动加载配置。保留通用入口文件，客户端专有字段放在安装说明里。
- 把三条路线共同的要求提前核对。用户授权代选时按给定标准选择，只索要成品时直接交付。详见[工作原理](README.zh-CN.md#how-it-works)。

### 首次试用

- 从原项目里核对仍有效的要求，按延续、局部改变、重新设计给出可执行的选择。决定权交还给用户。
- 按需读取独立委托和外部评审指南。允许用原话委托，要求严格隔离而宿主做不到时停止委托。可分两次交给外部对话。
- 用原生选择或文字提问。开场至多三题，用户已说只用当前对话就跳过加人和外评。允许改选并只交最终成品。
- 未确认落实的要求继续保留。三个方向都要接受原目标的检验。
- 附中英文首页、免安装简版及[模拟题](tests/cases.md)。安装目录只含 5 个文件。

## 复测

在仓库根目录用 Python 3.9 或更新版本运行 `python -B tests/check.py`，Windows 也可用 `py -3 -B tests/check.py`。脚本只读文件，检查两份首页、相对链接、图标路径、技能目录与关键提示，并从已保存的逐题评分复算结果。它不调用模型。使用技能无需 Python。

在新的项目会话里，先用普通返修要求检查是否误触发。接着显式调用，再选另一条可行路线并改口。判断交付物是否只改指定部分。另开会话检验开场能否等待，取消后有没有多派人。用从未参与调优的新题重复一次。

## 已知边界

- Linux 隔离测试覆盖 Codex CLI 0.172.0-alpha.2 的项目发现、同名副本、展示字段、同版替换和移除。未连接模型。尚未验证跨版本更新。
- Windows 文本交互已有模拟试用。原生点选和关闭回传待核。Claude Code 只做了项目命令发现，OpenCode 只核对了文档。
- 模拟试验只涵盖文字交付，不能说明真实长期项目的效果。
- 本次模拟不涉及新增子代理、真实外评、上传或对外发送。
