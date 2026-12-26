<p>
  <a href="https://bygaogao.github.io/breakout/film-zh.html">
    <picture>
      <source media="(max-width: 639px)" srcset="assets/cover-zh-compact.png">
      <img src="assets/cover-zh.png" alt="Breakout　留住来路，破开定式。 观看 45 秒短片。">
    </picture>
  </a>
</p>

**简体中文** · [English](README.md) · [短片&nbsp;00:45&nbsp;↗](https://bygaogao.github.io/breakout/film-zh.html) · [交互单页&nbsp;↗](https://bygaogao.github.io/breakout/zh.html)<br>[工作原理](#how-it-works) · [安装](#install) · [试用](#try) · [终版说明](#final-release)

# 你最想让 Agent 忘掉什么？

**它自己的解法。**

改到第五轮，鼠标已经悬在「新建对话」上。

你并不是想推倒重来——已经拍板的决定、排掉的死胡同、花半天时间才校准的细节，全都在这条来路里。你唯一想抹掉的，是 Agent 对自己第一版方案的执念。

一旦落子，模型便很容易困在自己最初画下的轨道里：嘴上说着「你说得对」，端上来的仍是同一条死胡同的第五种写法。可真点下「新建对话」，半天磨出来的默契又得归零重讲。

<p>
  <picture>
    <source media="(max-width: 639px) and (prefers-reduced-motion: reduce)" srcset="assets/thread-zh-compact.png">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/thread-zh.png">
    <source media="(max-width: 639px)" srcset="assets/thread-zh-compact.gif">
    <img src="assets/thread-zh.gif" alt="橙线经过三个固定点，再穿出回环。保留决定，重审假设。">
  </picture>
</p>

**Breakout · 破局** 就是为这一刻写的 Agent Skill。在原对话里唤出它，留住已经拍板的事，找出那个改了五轮却从没动过的前提。

**Alpha 02 · 改主意，别漏条件。** 你可以只问一个前提，也可以要三条去路。等你选定，哪怕最后只交三行，写给接手人的条件也要从原话里找回来。

[选一句带回你的对话 ↗](https://bygaogao.github.io/breakout/zh.html#summon) · [看看这次改了什么](CHANGELOG.zh-CN.md) · [读那封预写的终版说明](#final-release)

<a name="how-it-works" id="how-it-works"></a>

## 一次点名，三步破局

唤出 **Breakout** 时，判断先于动手。你可以走完三步，也可以从卡住的那一步开始。

1. **先清底牌**　对照原话、成品和反馈，分清已经拍板的、已经撤回的、提过还没做的。只有缺了答案会改变判断时才问，最多三题。
2. **三路并列**　比较 **A · 沿用原案**、**B · 替换关键一环** 和 **C · 重新设计**。每条路说清第一步、代价、怎么验收和何时停手。原方案也能赢。
3. **交还拍板权**　推荐一条路，也写明**什么证据会让它改选**。你可以驳回、混搭或授权代选。写短稿时，先安放数量、时限与例外，再删解释。只改一处时，其他文字原样保留。

<p>
  <picture>
    <source media="(max-width: 639px)" srcset="assets/paths-zh-compact.gif">
    <img src="assets/paths-zh.gif" alt="A 沿用原案，B 替换关键一环，C 重新设计。">
  </picture>
</p>

### 使用边界

- **点名调用**　Codex 已关闭隐式调用。其他客户端可能仍会加载技能简介，手动调用设置见下方。
- **先判断，后执行**　评估不授权改文件、外发或增加代理。需要独立复核时先征得同意。也可只生成脱敏材料，由你决定是否转交。
- **打开就能检查**　[5 个静态文件](skills/breakout/)，包括 Codex 引用时的[专属图标](skills/breakout/assets/icon.svg)。技能本身没有脚本、后台服务或额外密钥。

<a name="install" id="install"></a>

## 安装到你的电脑

**第一次用，复制这句话给你的 Agent。** 安装一次，各项目都能用。团队共享或只想试一试，可以展开下方的单项目安装。

> 请从 https://github.com/bygaogao/breakout 的 v0.1.0-alpha.2 安装 skills/breakout 全部 5 个文件到我的个人技能目录。发现同名副本先停下告知我。Claude Code 或 OpenCode V2 请在安装副本 SKILL.md 的 name: breakout 下加 disable-model-invocation: true。装好后核对来源和唤醒方式。

**已经装过 Alpha 01？** [复制升级口令 ↗](https://bygaogao.github.io/breakout/zh.html#install/codex/update) · [手动升级与回退](CHANGELOG.zh-CN.md#upgrade)

**手动安装**　 **[下载技能压缩包](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.2/breakout-v0.1.0-alpha.2-skill.zip)** · [查看 5 个源文件](skills/breakout/) · [SHA-256 校验值](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.2/SHA256SUMS.txt)

解压后取出 `breakout` 文件夹（克隆仓库则取 `skills/breakout`），放入你常用工具对应的**个人全局路径**（Windows 下 `~` 即 `C:\Users\<你的用户名>`）：

**[Codex](https://developers.openai.com/codex/skills/)**　`~/.agents/skills/breakout/SKILL.md`<br>桌面端输入 `$break` 点选条目；CLI 或 IDE 插件输入 `$breakout` 或 `/skills`。

**[Claude Code](https://code.claude.com/docs/en/skills)**　`~/.claude/skills/breakout/SKILL.md`<br>输入 `/breakout`（建议在 `SKILL.md` 顶栏加 `disable-model-invocation: true` 关闭自动触发）。

**[OpenCode](https://opencode.ai/docs/skills/)**　`~/.config/opencode/skills/breakout/SKILL.md`<br>V2 输入 `@breakout`，或要求按 ID 加载 `breakout`。也能识别前两种目录，已有副本无需重装。仅手动调用时同样可在安装副本加入 `disable-model-invocation: true`。

<p>
  <a href="https://bygaogao.github.io/breakout/zh.html#summon">
    <picture>
      <source media="(max-width: 639px)" srcset="assets/keys-compact.png">
      <img src="assets/keys.png" alt="选择客户端并复制唤醒口令。Codex 输入 $breakout，Claude Code 输入 /breakout，OpenCode V2 输入 @breakout。">
    </picture>
  </a>
</p>

技能用中文写成，按你的对话语言回复。请复制完整目录。只拿 `SKILL.md` 会缺少复核指南、Codex 图标和调用设置。

<details>
<summary>只想装进单个项目？（随仓库共享给团队，或隔离测试）</summary>

如果你希望把技能随某个代码仓库一起提交共享，或只想在单个空项目里隔离试用，把 `breakout` 文件夹放进**该项目根目录下**对应的隐藏目录即可（选一行落盘，新开项目会话后生效）：

**Codex**　`.agents/skills/breakout/SKILL.md`<br>桌面端选择器右侧会分别标注「个人」或「项目」，悬停可核对完整路径。

**Claude Code**　`.claude/skills/breakout/SKILL.md`<br>同样建议在副本 `SKILL.md` 的 `name: breakout` 下方加一行 `disable-model-invocation: true`。

**OpenCode**　`.opencode/skills/breakout/SKILL.md`<br>OpenCode 会同时扫描 `.agents` 与 `.claude`，同一项目内只放一份即可。

更新版本时，先将旧目录移出扫描路径备份，再拷入新目录并按需补回宿主专属字段；移除时移走对应目录并新开会话确认即可。[查看各客户端实测兼容矩阵](tests/hosts.md)。

</details>

<a name="try" id="try"></a>

## 在卡住的那条对话里唤出它

<p>
  <picture>
    <source media="(max-width: 639px)" srcset="assets/summon-zh-compact.gif">
    <img src="assets/summon-zh.gif" alt="在原对话输入 $breakout，先分清决定和假设。即使它推荐 B，你仍能选 A，并带上未完成的修改。">
  </picture>
</p>

**只想找出盲点**

> `$breakout` 改了好几轮，哪个前提一直没变？只指出一个，给出依据和最省力的验证办法。只用当前对话，先别动文件。

**想比较三条路**

> `$breakout` 改了这么多轮，哪个前提一直没变？只写四行。首行写前提和依据，后三行各给一条路，标出首选和改选条件。只用当前对话，先别动文件。

**已经决定，拿三行成稿**

> `$breakout` 走改动最小的那条，带上仍有效的条件。只交三行，目标、做法、验收各一行。让没看过聊天的人也能照做。只用当前对话，不动文件。

[选择客户端并复制口令 ↗](https://bygaogao.github.io/breakout/zh.html#summon)　Claude Code 用 `/breakout`，OpenCode V2 用 `@breakout`。

<details>
<summary><strong>眼下那条对话还没装技能？</strong>展开复制免安装简版，原地救急</summary>

如果此刻你正卡在一条已经聊了很久的网页端或旧会话里、来不及重开窗口加载新技能，直接把下面整段指令贴进当前对话，再补一句你卡住的抉择即可：

```text
回看这段对话里的原话和成品。分清已定、撤回和还没落实的要求。找出反复修改却没动过的前提，给出依据。只问会改变判断的未知条件，最多三题，等我回答。只用当前对话，不改文件，不外发。

比较沿用原案、替换关键一环和重做。每条给具体动作、代价和验收办法。推荐一条，写清什么证据会让你改选。原方案可以胜出。我选定就按我的来。写成稿时从原话找回数量、时限、适用条件与例外，压缩解释，保留执行条件。只改一处时，其余逐字保留。
```

</details>

<details>
<summary>一句普通提示够不够用？对照评测与诚实边界</summary>

[Alpha 02 的三行交接复测](tests/handoff.md#zh)单独记录。下面是 **Alpha 01** 的结果。

很多时候，一句普通提示就够了。在十道新编的三轮返工模拟题中，一句普通提示、免安装简版与完整版 Breakout 在首次规定格式交付中都拿到了 **10/10**（另开新对话粘贴完整记录为 9/10）。

差异主要体现在随后三道不设字数上限的开放决策题里：完整版 Breakout **每一次（3/3）**都主动写明了足以推翻自身推荐的反例证据（普通提示为 1/3）；但在最后压缩为三行极简交接单时，更长的推演并不能自动保证零遗漏。两轮测试均为中文单次运行，样本量小，不构成普遍更准或更省时间的承诺。

[完整试验设计与原始数据](tests/comparison.md) · [更多模拟题库](tests/cases.md) · [提交边界反馈](https://github.com/bygaogao/breakout/issues/new?template=02-report-zh.yml)

</details>

## 最后一行指令

世上绝大多数软件都在渴望生长：更多的功能、更长的指令、更深的依赖。

**Breakout** 从写下第一行起，走的就是相反的方向。

我们也拿 Breakout 审视它自己——把同一段返工历史交给同一个模型，分别跑一次完整版、删去一条规则的版本，以及不挂任何技能的普通对话。只要某条规则拿掉之后，模型依然能稳稳守住约束、识破走偏的前提、听从你的拍板，那条规则就该退场。

早期一次自评里，Breakout 曾建议给自己加一条新规：强制检查三条备选路线是否暗中押注了同一个假设。我们做了对照测试。加与不加这句话，模型都抓出了同一处症结。看到结果后，提议加规则的那个 Agent 主动撤回了建议。

那一天，我们少写了一句话。下一次，或许就能删掉一句。

![脚手架一步步拆去，拱门和橙色的拱心石依然稳稳立着。](assets/scaffold.png)

所有脚手架的宿命，都是在建筑落成的那一刻被拆去。我们希望 Breakout 就这样，一句一句做减法，**直至将自己彻底归还给空白**。

也许终有一天，你又在某段漫长的对话里卡住，习惯性地敲下 `Breakout`。指尖还没落下回车，对面的 Agent 自己先停住了：

> 「等等。我们已经在同一个前提上打了三轮补丁——要不要先退一步，看看最初真正想解决的是不是这件事？」

那一刻，你会顿一下，然后按下退格键，把刚打好的那个词轻轻删掉。

![逐字删去 Breakout，线条一根根退场，最后只剩一枚橙色句点。](assets/coda.gif)

<a name="final-release" id="final-release"></a>

### 写给未来的终版说明

*预写于 Alpha 01 · 日期未至*

> **Breakout · 终版**
>
> 今天，我们删去了最后一行指令。
>
> 曾需要借它破局的模型，如今已学会审视自己的预设，放下走不通的执念，重新回到真正重要的问题上。
>
> 再无一事需要言传。
>
> 至此，Breakout 真正完成。

---

[版本记录](CHANGELOG.zh-CN.md) · [English](README.md) · [MIT 许可协议](LICENSE)

© 2026 GAOGAO。本项目原创的技能指令、代码、文档、评测记录与视觉图形均以 MIT 许可开源。
