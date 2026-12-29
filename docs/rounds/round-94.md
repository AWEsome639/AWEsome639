# Round 94 · 索引页也有了「在动」的那一节

日期：2026-12-30

<p align="center"><i>栅格排得再整齐也会旧，所以每隔一刻钟就有一道光斜切进去。</i></p>

## 改了什么

两个仓、三个 commit：

1. `sitemap.xml` 8548 → 9049（commit `d4b52974`）：now 块补上 R93 新图 `hQPuxQEmDB`；repos 块补入本轮新图 `nR5aBgcqsE` 并把 lastmod 改成 12-30。现在 15 个 `<url>`、30 个 `<image:image>`，两种计数都比上轮多 2。
2. `repos.html` 12448 → 13240（commit `53d81010`）：导航里补上 `Now`（原本十项，现十一项）；`03` 之后新增 `04 这一页也在动` 一节与一张新图。
3. 本文件（round-94.md）。

## 为什么这么改

R93 已把新图放上 `now.html`，但 sitemap 的 now 块还停在两张，图上索引与页面不同步——这是欠了一轮的账，先还。

`repos.html` 是全站唯一还缺 `Now` 入口的正文页，导航只剩九页可点；索引页写得再全，读者看不到「现在在动什么」还是会以為这页是静态的。所以除了补入口，还直接加了一节：把「每刻钟往前挪一小格」这件事写在索引页自己的身上。

新增那一节的措辞避开了具体数字，只描述机制，不与任何已发布事实冲突。

## 复核

`sitemap` 回拉 `ElementTree` 解析通过，15 / 30 计数正确。`repos.html` 按基准 blob `5a069c98` 整篇重推，回执 size 13240 与本地现算值相同；按新 commit sha 回拉 `diff`，差异只剩我新写那句里自己改的「将」（本地稿写的是「把」）。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `nR5aBgcqsE` | 一排极薄玻璃竖板立在细基线上，一道窄斜光带切开最右几片，切口边缘透薄荷绿 | `repos.html` §04 之后 + sitemap repos 块 |

本地 `covers/` 已收（现 143 个）。短链为 30 天签名票据，到期要换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `d4b52974` | sitemap now 块补 hQPuxQEmDB、repos 块补 nR5aBgcqsE（8548 → 9049） |
| `53d81010` | repos 导航补 Now、新增 §04 与图片（12448 → 13240） |

## 待办池快照

- ✅ sitemap now 块与 page 同步
- ✅ `repos.html` 导航覆盖到 Now
- ⬜ `map.html` 轮次表仍停在 88，R89–R94 六行未补（3 轮前已记，属 30KB 级重推，需单独占一轮）
- ⬜ `writing.html` 由脚本生成、需 `gh` 登录：blocked（第十七轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 72 轮）
- ⬜ 主台账 41KB 无局部 patch 接口，R36–R94 未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ 主台账图片底库仍写 83，实际 gallery 105、`covers/` 143
