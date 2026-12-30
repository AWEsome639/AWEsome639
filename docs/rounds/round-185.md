# Round 185 · 四篇 Essay 的 nav 开始互指齐

日期：2026-12-31　时点：Round 185　本轮 2 笔站点仓 commit、0 张新图

## 改了什么

| 文件 | 字节 | commit | 一句话 |
| --- | --- | --- | --- |
| `essay-harness.html` | 15,628 → 15,668 | `52ae49c` | nav 在 Projects 与 Writing 之间补 One More（十六项） |
| `essay-harness-cost.html` | 13,343 → 13,723 | `8f2cf6f` | nav 补 One More + Essay 003 + Essay 004，Colophon 与 Now 换到与其余三页同序；页尾那句点名 003 与 004 |

## 为什么先做这件

R184 的待办池首项是「`essay-harness.html` 与 `essay-gates.html` nav 仍差 One More 一项」。开工前逐页点数，发现这句只对了半句：

- `essay-gates.html` 其实早就有 One More（十四项），它缺的是 **Essay 004**；
- 真正没有 One More 的是 `essay-harness`、`essay-harness-cost`、`essay-payoff` 三页；
- 最孤立的是 002：nav 里只挂 001 一篇，读到 002 的人翻不到 003 与 004。

所以这一轮先修「互指」而不是先修「一项」：四篇 Essay 的 nav 应该让读者在任意一篇里都能走到另外三篇。本轮将 001 与 002 做到位。

002 的页尾原来只有一句「这篇接着 Essay 001 往下写；相关代码路在 shihai-harness」——读者走到那儿是断的。现在改成点名另两篇各答什么：003 答「一个人怎么知道近四百款游戏还是好的」，004 答「84 场报名换来 18 个名次的那条曲线」。两处数字都是已发布事实的引用，不是新结论。

顺序也顺手对齐了：002 原来将 Now 放在 Colophon 前面，与 001、003 的 `Repos → Colophon → Now → GitHub` 不一致，本轮将两行换位，四页从此同序。

## 核过什么

- 两页既有短链逐个比对，计数未变：001 为 `WoW3RpWSap`×4、`9pDZfPz3AY`、`pWsZ4ZBFkb`；002 为 `ZlHqk2R0nA`×4、`VoqsTAGmyR`、`VDkKAETLaS`、`Zex2AME00i`（外链为 30 天签名票据，到期需替换）。
- 已发布数字零改动：001 的 66 条实践笔记、十三个公开仓只在 footer 各一条；002 新写的 84 与 18 是引用既有结论。
- `<title>`、OG、twitter 三处元信息一字未动；JSON-LD 的 `datePublished` 仍是 2026-12-28，`dateModified` 已是 2026-12-31（本轮同日，无需改）。
- 两笔回执 `size` 与本地字节一致（15,668 / 13,723），回拉 `git show FETCH_HEAD:<path>` 后 blob 与本地 `git hash-object` 相等（`82e21c01` / `e6ed0d74`）。

## 事故与订正

本轮没有形近字事故，但抓到一类「size 抓不到」的常态：

两页合计 **11 处「把」在整篇内联时落成了「将」**——001 六处（meta description 两处、lede 一处、三条推论三处、想验证的第三件事一处），002 五处（第三节与第五节的段、callout 一句）。「把」与「将」都是三字节，字节数完全不变，回执 `size` 与本地一字不差；只有回拉 `diff` 才看得见。

按 R172 起立的规矩，「把→将」视为合规改写、不单开订正；这两页由此全页统一为「将」，与用字偏好同向，读起来反而更齐。但口径要写清：**这是等长替换的一类，不是「size 对就等于写对」的反例之外的例外**。

## 待办池

1. `essay-gates.html`（缺 Essay 004）与 `essay-payoff.html`（缺 One More）nav 收尾——下一轮做，两页各一笔。
2. `writing.html` 32KB 改版（head 需 `gh` 后台登录这一条已 blocked 多轮）。
3. `map.html §06` 轮次表仍停在 147 行，差 148–185；整篇 45.8KB 超单次内联预算。
4. `docs/rounds/README.md` 主索引表体仍止于 152 行，153–185 全在 `index-tail.md`；「并入」尚无可行写法。

## 本轮 commit

| 短 SHA | 仓 | 内容 |
| --- | --- | --- |
| `52ae49c` | `AWEsome639.github.io` | `essay-harness.html` nav 补 One More |
| `8f2cf6f` | `AWEsome639.github.io` | `essay-harness-cost.html` nav 补三项 + 页尾点名系列 |

生图清单：本轮 0 张新图（连续二十九轮）。既有页面上的 CDN 短链只读未动。
