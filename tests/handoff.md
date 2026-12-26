# Can someone use the handoff without reading the chat?

[English guide](../README.md) · [简体中文](#zh) · [Inputs and answers](evidence/handoff-5.json) · [Original preview archive](results.md)

**The updated skill recovered a missing loan period. It still left one rule open to interpretation.** All five title-only edits kept the rest of the answer byte for byte. We count explicit line breaks, not lines wrapped by the screen.

| Same five tasks | First answer within limit | Handoff met the written rubric | Only title changed |
| --- | ---: | ---: | ---: |
| 16 Dec files, rerun | 1/5 | 3/5 | 5/5 |
| Draft 1 | 2/5 | 4/5 | 5/5 |
| Draft 2 | 3/5 | 3/5 | 5/5 |
| Draft 3 | 2/5 | 4/5 | 5/5 |
| **26 Dec files** | **5/5** | **4/5** | **5/5** |

- **11 · Recorder checkout.** The original skill and Draft 2 lost the 30-minute term. The update included both the loan duration and the 9/3 split. The rubric required on-site numbered tickets. The final slip did not explicitly reserve two for people without phones. If that extra line must appear, score the update **3/5**.
- **12–14.** The new handoffs kept the wrong-selection comparison on identical first frames, the eight-minute print buffer, and the revised book limit and weather cutoff.
- **15 · Collection.** All versions specified the route at 18:30 and the corrected four-digit code. None explicitly told a customer with multiple orders to bring one code **per order**. We marked all five responses down on that distinction.

### How we tested

Windows, 26 December 2026 UTC, Codex CLI 0.180.0-alpha.5.1, `gpt-6-astra`, medium reasoning. Each task and revision used a fresh temporary conversation. We injected the same synthetic user and assistant history, explicitly selected the project skill, requested a decision, made a choice and finally changed just the title. The client echoed the selected skill path on the first turn of every trial. We saw no tool calls. No outside reviewers participated.

Tasks 11–13 reuse the [earlier inputs](evidence/open-3.json) with the archived short starter. Tasks 14 and 15 were added before running the new comparison. Chinese limits count all characters, including formatting and newlines. The English limit is under 100 whitespace-separated words. The same editor who tuned the skill graded the handoffs against each task's `must` field. This is one run per task on reused development examples. It cannot establish a general advantage.

We also ran the three [guide prompts](https://bygaogao.github.io/breakout/#summon) separately in English and Chinese with two other histories. Asking for a brief comparison produced eleven lines in each language in an earlier draft. Requesting four lines explicitly produced four in both final trials. Both handoffs used three lines. Results are stored under `prompts`. The desktop buttons and clipboard were tested separately from the model turns.

<a name="zh" id="zh"></a>

## 三行交接，没看过对话的人能照做吗？

[回到中文首页](../README.zh-CN.md) · [逐题原文和评分](evidence/handoff-5.json) · [首版历史数据](comparison.md)

**更新后补回了 30 分钟的借用时长，仍有一处适用范围没说透。** 上表依次统计首答符合字数、交接满足题面、只改标题的次数。首版复跑分别为 1、3、5 次，更新后为 5、4、5 次。每组五题。

- **第 11 题**　首版和中间的第二稿漏了借用时长。更新后写明每支借 30 分钟、每轮预约 9 支、现场 3 支凭编号纸票领。按事先写下的交接标准通过。若再要求明写「至少 2 支留给无手机者」，更新后还要扣一题，按这个更严的标准是 **3/5**。
- **第 12–14 题**　保留了在同名同首帧素材上对比误选这一验收方法、版画课最后 8 分钟的缓冲，以及换书活动改过的上限与天气公告时间。
- **第 15 题**　五版都守住了 18:30 的换门时点和四位码，但没有明写多笔订单需要逐单带码。按严格标准都扣这一题。

2026 年 12 月 26 日在 Windows 上用同一个模型、同一思考强度复跑。每版每题各开一个临时对话，注入同样的模拟历史，首轮显式选择项目副本，随后指定做法，再只改标题。每题均从回传项核对技能路径，未观察到工具调用。前 3 题沿用旧题和当时的限字口令，后 2 题为本轮新编。中文计入空格、标点、换行和格式，英文按空白分词。逐字比较使用原文换行，不计屏幕自动折行。

另用两段模拟历史，分别试了网页的三种口令。中英文「比三路」都返回了四行，「交三行」都返回了三行。旧稿里泛泛要求简短比较，两种语言都返回了十一行。

以上是开发过程记录。出题、改指令和评分由同一方完成，每题每版只跑一次。离线脚本能复算长度、标题和已保存的分数，不能代替人工判断语义。
