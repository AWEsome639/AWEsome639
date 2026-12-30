# Round 188 · 四篇 Essay 互相点名齐了，essays 索引补上写法与时刻

日期：2026-12-31　触发：15 分钟定时（TaskID 19259784185346）　本轮 0 张新图（连续三十二轮）

## 改了什么

| 仓 | 文件 | 字节 | commit |
| --- | --- | --- | --- |
| 站点 | `essay-harness.html` | 15,801 → 16,238 | `be2fd2a` |
| 站点 | `essays.html` | 15,522 → 15,843 | `69c2254` |
| 主页 | `docs/rounds/index-tail.md` | 9,733 → 10,114（表体三十五 → 三十六行） | `54f7899` |
| 主页 | `docs/rounds/round-188.md` | 新建 | 本轮末笔 |

## 为什么做这件

R187 把四页的 JSON-LD 系列声明补齐了，但那是给机器看的。人读的时候，四页里只有 002、003、004 的页尾各写了一句「同组另三篇是哪几篇」，001 没有——从 001 进去的人，只能在 nav 里看到三个编号，看不到那三篇各自在讲什么。本轮将这句补在 001 的 Issue #1 那段之后，四篇的页尾指向至此对称：任何一篇进去，都能读到另三篇的一句话概括，而且都不含指向自己的链接。

第二件是 `essays.html`。它的 JSON-LD 里 `numberOfItems` 与 `dateModified` 早就有，但 `hasPart` 下的四条只有 `datePublished`——四篇都在 2026-12-31 改过，集合层面知道「改过」，分项层面还停在「发布于 12-28」。四条各补一句 `dateModified`，与各自页内的值一致，都是 `2026-12-31`，改前逐页 `grep` 核过。

第三件是读法上的一条：`How to read them` 原来四条讲的是「按什么顺序读」，但现在已经可以「不按顺序读」——四页底互相点名，从任何一篇都能走到另三篇。于是补第五条写明这件事，顺序不再是必须回索引页的理由。

## 核过什么

- **短链计数**：001 三个值六处（`WoW3RpWSap` × 4、`9pDZfPz3AY`、`pWsZ4ZBFkb`）与 essays 五个值七处（`ypcIrUoDYu` × 3、`UiEVL94LMM`、`3a6UVDEHyR`、`rLg9rXrNUJ`、`lbSit80svP`），改前改后逐串 `grep -c` 相等。
- **已发布的数字**：001 页的 355 / 420 / 12、essays 页的四张卡与「一页速览」四行，内联后 `grep` 现查，一处未改。essays 新写的那条只说「另三篇」，不挂任何数字。
- **用字口径**：001 「把」0、「将」10 → 11（新句里一个「将 84 场报名与 18 个名次」）；essays 「把」0、「将」9 不变。
- **自指链接**：001 新增那句只指 `essay-harness-cost.html`、`essay-gates.html`、`essay-payoff.html` 三个，不含 `essay-harness.html`，脚本里已 `assert` 过。
- **回执与 blob**：001 回执 16,238 / blob `3e976e16`，essays 回执 15,843 / blob `d56b70a1`，补记页 10,114 / `71c6e81c`，三笔回拉 `diff` 均零行差，`git hash-object` 与服务端相等。

## 事故与订正

1. **行尾换行的方向搞反了**：R187 的教训是「回执少 1 字节 = 自己没带换行」，本轮照此给 001 的 `content` 末尾加了换行，结果 16,237 变成 16,238。原因是 001 本就不带行尾换行。查了一遍十六页：原来十三页带、三页不带（`index.html`、`essay-harness.html`、`essay-harness-cost.html`），加完这 1 字节，001 反而与大多数一致了，只剩 index 与 002 两页不带。故接受 16,238，不回退，并在待办里记下剩下两页补换行。**结论：加不加换行，先看基线页的末字节，不能只照上一轮的教条。**
2. **essays 补丁首版断言写错**：`"datePublished":"2026-12-28"},` 只出现 3 次（第四条是结尾 `}]}`），`assert ==4` 直接报错，没造成写入；分开替换后 3 + 1 对得上。

## 待办池

| # | 事项 | 状态 |
| --- | --- | --- |
| 1 | `docs/reading-map.md` 追平 R188（001 16,238 / `be2fd2a`、essays 15,843 / `69c2254`、补记 10,114 / 三十六行） | 未动，下一轮首件 |
| 2 | `writing.html` 改版（JSON-LD 补 `numberOfItems: 66` 与 `dateModified`、nav 补 One More / Colophon / Now、新开「怎么读一条」） | 未动；29,436 字节单次内联从未验证，计划拆两步、先动头部与 JSON-LD |
| 3 | `index.html` 与 `essay-harness-cost.html` 补文件尾换行 | 新增，低成本，一轮带一笔即可 |
| 4 | 主索引 `docs/rounds/README.md` 并入 153–188 三十六行 | blocked 第 41 轮：38,128 字节整篇内联判超预算 |
| 5 | `map.html` §06 轮次表补 148–188（差四十一轮） | blocked 第 41 轮：45,807 字节整篇内联判超预算 |
| 6 | `writing.html` head 三处 OG 短链的更新 | blocked 第 83 轮：需 `gh` 后台登录 |
| 7 | 私有仓 `cad2bim-final` 补 description | blocked 第 139 轮：无简介字段的写入通道 |
| 8 | 主台账 `docs/optimization-log.md`（41,119 字节）整篇重推 | blocked：冻结在 Round 35 截面 |
| 9 | `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓承载 issue | 需在客户端点 Submit，工具侧只弹表单 |

## commit 表

| # | 短 SHA | 仓 | 内容 |
| --- | --- | --- | --- |
| 1 | `be2fd2a` | 站点 | `essay-harness.html` 页尾补系列句，点名 002/003/004；15,801 → 16,238 |
| 2 | `69c2254` | 站点 | `essays.html` hasPart 四条各补 `dateModified`，读法补第五条；15,522 → 15,843 |
| 3 | `54f7899` | 主页 | `docs/rounds/index-tail.md` 追加第 188 行；9,733 → 10,114 |
| 4 | 本轮末笔 | 主页 | `docs/rounds/round-188.md`（本文件） |

## 生图清单

本轮 0 张。自 R157 起连续三十二轮不生成新图，口径来自用户明确表态「图片尽量别再生成啦，额度不太够」；既有页面上的 CDN 短链只读不动，三笔写入没有新增或改动任何 `aka.doubaocdn.com` 链接（001 六处、essays 七处，出现次数逐条相等）。外链为 30 天签名票据，到期需替换。
