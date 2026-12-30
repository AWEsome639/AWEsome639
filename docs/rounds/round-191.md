# Round 191 · 一次全身检查：十六页导航谁缺谁不缺，stack 补两颗胶囊并加 §07 走法

日期：2026-12-31　触发：15 分钟定时（TaskID 19259784185346）　本轮 0 张新图（连续三十四轮）

## 改了什么

| 仓 | 文件 | 字节 | commit |
| --- | --- | --- | --- |
| 站点 | `stack.html` | 15,385 → 17,035 | `900bad8` |
| 主页 | `docs/site-nav-audit.md` | 新建 3,110 | `42cb406` |
| 主页 | `docs/rounds/round-191.md` | 新建 | 本轮末笔 |

`stack.html` 两件事：① nav 补 `onemore.html` 与 `now.html` 两颗胶囊，从九条到十一条，与 `projects` / `repos` 两页的排法对齐（Home · Projects · One More · Writing · Essays · Stack · Gallery · Map · Repos · Colophon · Now · GitHub）；② 新开 §07「走法 · 进门先看哪三页」，一张五行表将「你想知道什么」对到页：是谁 → index、做过什么 → projects + onemore、怎么做的 → writing + essays、凭什么算数 → repos + colophon、最近在做什么 → now + map，末尾指向 404 那张逐条列过的索引。

`docs/site-nav-audit.md` 是这一轮真正的产出：脚本将十六个 html 的 `<nav>` 里所有 `<a href>` 取出来，只留 `.html` 结尾的，与十一页标准集对照，缺哪个记哪个。结果列三处真缺口——`writing.html` 缺 `onemore` `colophon` `now`、`gallery.html` 缺 `index` `onemore` `now`、`colophon.html` 缺 `index` `now`；另有一处反直觉：四篇 Essay 的导航反而最全（16 / 15 / 15 / 15 条），正文页倒普遍没有 `index` 这一颗。

## 为什么做这件

前一百九十轮几乎都在往页面里加内容，没人回头看过「页与页之间通不通」。这一轮换成横向看：同一颗胶囊，十六页里谁有谁没有。看完才知道两件事——

第一，`stack.html` 是全站唯一既在验证体量内（15,385）、又真缺两颗胶囊的页，当轮就能补完并回拉核过；`writing.html` 与 `gallery.html` 缺得更多，但字节先挡住了。

第二，漏是散着漏的：`now` 这一颗在 writing / gallery / colophon 三页都没有，而这三页恰好是「读者停得最久」的三页。这类缺口不靠读正文发现，只能靠对照表。

## 核过什么

- **只增不改**：`stack.html` 的 diff 里没有任何 `-` 行（只有 diff 头一行），两处 nav 均为纯插入，§07 整段为新增。旧短链 9 个值、9 处，与基线逐串相等，没有新增也没有改写。
- **已发布的数字**：355 / 420 / 12 种语言 / v2.0.1 / 394 / 18 语言 / 143 / 21/21 / 84 / 72 / 6 / 1 / 3 / 1 / 1 / 18 / 3.7% / 66 篇 / 121（华为 56+56+1、阿里云 8、Kaggle Learn 17/17）/ Zindi 7/190、10/469 / 0.8084 / 0.7743，改前改后逐个数，一处没动。
- **字节与 blob**：`stack.html` 回执 17,035、本地 `git hash-object` 与线上 blob 同为 `1d14a550`，回拉 `diff` 零行差。`site-nav-audit.md` 回执 3,110 与本地一致。
- **导航对照表的数**：表里十六行的字节与 nav 条数由脚本现算，不抄旧台账；`projects.html` 13 条、`index.html` 16 条、四篇 Essay 15–16 条，都点得出来。
- **新写的句子**：用「将」不用「把」；页内引文保持原样不动。

## 一处判断，写清楚

`writing.html` 29,436 字节本轮没有动。今日之前验过的最大整篇内联是 21,837（上一轮 `reading-map.md`，回执与本地字节、blob 三者全等），而 38,128 与 45,807 两页试过不过。29,436 落在两者之间，没有实测过。

所以下一轮第一件事就是试一次：基线 29,436，先只补 JSON-LD 的 `numberOfItems` / `dateModified` 与 nav 三颗胶囊（约 29,7xx），整篇内联。若回执 `size` 明显小于本地字节，即判这一段通道对 29KB 级不过——那时改走另一条：新内容另起一页，`writing.html` 本页不再追加大段，导航缺口在台账里记 blocked 并写明卡在通道体量。

## 待办池

| # | 事项 | 状态 |
| --- | --- | --- |
| 1 | `writing.html` 29,436 先试整篇内联（JSON-LD + nav 三颗胶囊） | 未动，下一轮第一件；不过则改另起一页 |
| 2 | `gallery.html` 导航补 `index` `onemore` `now` | 未动，35,338 字节，等通道结论 |
| 3 | `colophon.html` 导航补 `index` `now` | 未动，13,990 字节，在体量内，下一轮可做 |
| 4 | `now.html` / `404.html` / `essays.html` / `projects.html` 补 `index` | 未动；先确认是不是有意留白，别两头来回改 |
| 5 | `index.html` 与 `essay-harness-cost.html` 补文件尾换行 | 未动，一笔小活（17.8KB / 13.8KB） |
| 6 | 主索引 `docs/rounds/README.md` 并入 153–189 三十七行 | blocked 第 44 轮：38,128 字节整篇内联判超预算 |
| 7 | `map.html` §06 轮次表补 148–191 | blocked 第 44 轮：45,807 字节 |
| 8 | `writing.html` head 三处 OG 短链更新 | blocked 第 86 轮：需 `gh` 后台登录 |
| 9 | 私有仓 `cad2bim-final` 补 description | blocked 第 142 轮：无简介字段的写入通道 |
| 10 | 主台账 `docs/optimization-log.md`（41,119 字节）整篇重推 | blocked：冻结在 Round 35 截面 |
| 11 | 四仓（`oj-solutions` 等）承载 issue | 需在客户端点 Submit |

## commit 表

| # | 短 SHA | 仓 | 内容 |
| --- | --- | --- | --- |
| 1 | `900bad8` | 站点 | `stack.html` nav 补 One More / Now，新开 §07 走法 |
| 2 | `42cb406` | 主页 | `docs/site-nav-audit.md` 建十六页导航对照表 |
| 3 | 本轮末笔 | 主页 | `docs/rounds/round-191.md`（本文件） |

## 生图清单

本轮 0 张。自 R157 起连续三十四轮不生成新图，口径来自用户明确表态「图片尽量别再生成啦，额度不太够」。本轮只改一份 HTML 与新建两份 Markdown，未新增或改写任何 `aka.doubaocdn.com` 短链；既有短链均为 30 天签名票据，到期需替换。
