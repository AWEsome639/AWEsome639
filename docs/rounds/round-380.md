# Round 380

2027-01-02。上一把把索引与站点接到了 R379，这一把把落后的五份描述型台账一步推平。

## 这一轮改了什么

- 台账 A（载荷 `dc8efbe` 3,856）：`docs/publish-checks.md` 接上 `### Round 379` 一章四段（索引两页、站点三页、结构数、合计）；`docs/shortlink-inventory.md` 时点句推到 Round 379、页面合计 481,275 → 483,287，§一 表里三行现量一并换，尾段续 Round 379 一段。
- 台账 B（载荷 `df87315` 4,782）：`docs/reading-map.md` 时点句、页表三行（含短号 `5101dfd`）、五层表里主索引与补记两行、落点顺序行、表外台账字节句九处；`docs/site-nav-audit.md` 三行字节、`map.html` 那格的链尾、§四 末句；`docs/rounds/sums-audit.md` 表体插 R379 一行。两载荷同支 runner `0eda5df` 顺序跑，五文件一次 add 一次 push。
- 数据 `674ae12`。

## 数

| 文件 | 改前 | 改后 | 差 |
| --- | --- | --- | --- |
| `docs/publish-checks.md` | 121,581 | 123,110 | +1,529 |
| `docs/shortlink-inventory.md` | 73,686 | 74,302 | +616 |
| `docs/reading-map.md` | 116,365 | 116,934 | +569 |
| `docs/site-nav-audit.md` | 69,599 | 70,363 | +764 |
| `docs/rounds/sums-audit.md` | 6,672 | 6,745 | +73 |

五份合计 387,903 → **391,454**。干跑与落地全等（五笔 `git ls-tree -l` 逐一对上）。

## 坑

① 核对单里 `483,125` 真值是两枚（R375 那句「481,123 → 483,125。」与 R377 那句「483,125 → 481,275」），我按一枚写了、一把就红；旧常数在历史段里往往还住着。
② 两份载荷的打印把「改后」当「改前」印（`len(rm.encode())` 取在替换之后），干跑看着像回跳；量真值只认 `git ls-tree -l`。
③ 对账页这回长 73 字节是真增量（+72 行文本 + 1 换行），不是 R378 那种双计。

## 待办池

- 索引与站点已到 R379、台账本轮也到 R379，两边对齐；下一个轮次从 R380 起。
- `docs/optimization-log.md` 自 Round 36 起未搬入、四仓承载 issue、私有仓 `cad2bim-final` 缺 description、`writing.html` head 三处 OG 短链：仍 `blocked`。
- `essays.html` 与四篇 Essay 的 nav 序收口，仍待奥森表态。

## 图

这一轮 0 张新生成图（连着第二百二十三轮）。短链皆为三十天签名票据，到期需替换。
