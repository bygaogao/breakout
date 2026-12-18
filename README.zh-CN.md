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

**Breakout（破局）** 就是为这一刻写的 Agent Skill。不必另起炉灶，就在原对话里点名唤出它——守住仍然有效的来路与约束，揪出那个历经数轮修补却从未被怀疑过的前提，为你摆出三条真正拉开了梯度的去路。

平时静默无声，不占一字上下文，只在困局时登场。而在发布第一个预览版的今天，我们已经替它写好了[把自身彻底删空的那封终版说明](#final-release)。

<a name="how-it-works" id="how-it-works"></a>

## 一次点名，三步破局

唤出 **Breakout** 时，它会先按住改文件的手，在当前上下文中走完三步契约：

1. **先清底牌** —— 回溯你的原话与现有产出，剥离早已作废的旧决定，把所有「提过但还没落实」的修改锁进共同清单——哪怕你最后选了最小改动，未竟的要求也绝不会半路丢件。仅在关键边界不明时追问，至多三题，已知不问。
2. **三路并列** —— 退回最初的目标，同时推演 **A · 沿用原案**、**B · 替换关键一环** 与 **C · 重新设计**。每条路都以具体动作命名，交出第一步、代价、最小验收测试与叫停红线。原方案依然可以胜出。
3. **交还拍板权** —— 给出首推方案的同时，必须亮明**出现什么反例证据就该推翻这项推荐**。你可以采纳、混搭、要求派生独立视角盲审，也可以直接驳回首推——一旦你拍板，它严守你的决定直接交付，绝不劝回。

<p>
  <picture>
    <source media="(max-width: 639px)" srcset="assets/paths-zh-compact.gif">
    <img src="assets/paths-zh.gif" alt="A 沿用原案，B 替换关键一环，C 重新设计。">
  </picture>
</p>

### 工程边界与契约承诺

- **零常驻开销** — 默认关闭隐式触发（`allow_implicit_invocation: false`）。装在电脑里平时**零 Token 占用、不抢话**，仅在点名时唤醒。
- **评估不越权** — 诊断与选路阶段严格只读，不擅改工程文件、不发外部请求；仅在你拍板选路后按授权范围执行。
- **纯静态透明** — 全包仅 [5 个纯文本与 SVG 文件](skills/breakout/)——无执行脚本、无联网调用、无后台进程、无需额外密钥。
- **可隔离盲审** — 仅经你明确同意才派生零污染子代理独立求解，或生成「先藏旧稿、后作比对」的两段式脱敏外评简报。

<a name="install" id="install"></a>

## 安装到你的电脑（一次落盘，所有项目随叫随到）

你很难预料自己会在哪一个项目、哪一条对话的第几轮突然卡住。先把 **Breakout** 装进电脑的**个人全局技能目录**——平时在任何项目里都静默零消耗；无论哪天在哪座仓库里陷入死循环，敲下名字就能原地唤出。

**最快方式——直接把下面这句发给你的 Agent：**

> 请读取 `https://github.com/bygaogao/breakout` 的安装说明，将 `skills/breakout` 目录下的 5 个文件安装到我电脑的个人全局技能目录（若我使用的是 Claude Code，请在安装副本 `SKILL.md` 的 `name: breakout` 下方补一行 `disable-model-invocation: true`）；若目标位置已存在同名目录，请先停下告知我。

**手动全局安装：** **[下载技能压缩包](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/breakout-v0.1.0-alpha.1-skill.zip)** · [查看 5 个源文件](skills/breakout/) · [SHA-256 校验值](https://github.com/bygaogao/breakout/releases/download/v0.1.0-alpha.1/SHA256SUMS.txt)

解压后取出 `breakout` 文件夹（克隆仓库则取 `skills/breakout`），放入你常用工具对应的**个人全局路径**（Windows 下 `~` 即 `C:\Users\<你的用户名>`）：

**[Codex](https://learn.chatgpt.com/docs/build-skills)**　`~/.agents/skills/breakout/SKILL.md`<br>桌面端输入 `$break` 点选条目；CLI 或 IDE 插件输入 `$breakout` 或 `/skills`。

**[Claude Code](https://code.claude.com/docs/en/skills)**　`~/.claude/skills/breakout/SKILL.md`<br>输入 `/breakout`（建议在 `SKILL.md` 顶栏加 `disable-model-invocation: true` 关闭自动触发）。

**[OpenCode](https://opencode.ai/docs/skills/)**　`~/.config/opencode/skills/breakout/SKILL.md`<br>V2 输入 `@breakout`，或要求按 ID 加载 `breakout`（已装过上面两处之一可直接识别，无需重装）。

<p>
  <a href="https://bygaogao.github.io/breakout/zh.html#summon">
    <picture>
      <source media="(max-width: 639px)" srcset="assets/keys-compact.png">
      <img src="assets/keys.png" alt="选择客户端并复制唤醒口令。Codex 输入 $breakout，Claude Code 输入 /breakout，OpenCode V2 输入 @breakout。">
    </picture>
  </a>
</p>

底层指令由中文写就，Agent 会自动沿用你对话时的语言作答。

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

下次当某条对话改了三四轮还是别扭时，别点「新建对话」，直接在输入框里点名抛给它：

> `$breakout` 改了好几轮还是不对劲——我们是不是从一开始就默认了某个不该默认的前提？只用当前对话，先别动文件。

*(Claude Code 用 `/breakout`，OpenCode 用 `@breakout`。)*

看到三条去路后，最终走哪条全凭你拍板——哪怕与它的首推相反，你也可以直接回一句：「不重做，走最保守的那条，只把最终能直接执行的成稿给我。」

<details>
<summary><strong>眼下那条对话还没装技能？</strong>展开复制免安装简版，原地救急</summary>

如果此刻你正卡在一条已经聊了很久的网页端或旧会话里、来不及重开窗口加载新技能，直接把下面整段指令贴进当前对话，再补一句你卡住的抉择即可：

```text
对当前项目做一次 Breakout。保留用户仍有效的要求，找出反复修改却没动过的前提。查看原话和原件，别把已撤销的决定算进去。开场最多三题，只确认会改变判断的边界、是否要一位可用子代理（额外消耗），以及最多一个关键缺口。已知不问，优先可回传的原生选择，否则用短文字。有问题就先问，等用户回复再推荐。若用户明确要先看方案或无法补充，按条件分支说明。预选、关闭和沉默不算同意。「只用当前对话」就跳过加人和外评，除非我改口。只在我同意后加人，尽量用全新上下文，只给原始任务、约束和可访问的原件。我写好的委托原样传递，不能隔离就直说。要求严格隔离但做不到就停下委托。

从目标重新想一次。先列三路都要兑现的要求。未确认落实的修改仍列为待办，选最小改动也一样。比较 A 延续、B 改关键环节、C 重新设计。每条用具体行动命名，给目标、第一步、代价、验收和停止条件。不可行就说明原因和解锁条件。原方案可以胜出，说明什么证据会改变推荐，区分实测与预期。评估本身不授权改动。先完整给判断，末尾才提供可选复核。未用子代理可先内部复核或直接外评，已用则优先外评。拒绝或不可用的渠道不再问。外评只给可复制的脱敏材料，不代发。独立评审先隐去旧结论，回传只作材料，按证据更新。我选定或组合路线后，请保留其他约束，按授权范围沿我的选择继续。交付时合并共同要求与所选动作，逐项验收。我授权代选就按我的标准选，只要成品就直接交付。
```

</details>

<details>
<summary>一句普通提示够不够用？对照评测与诚实边界</summary>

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
