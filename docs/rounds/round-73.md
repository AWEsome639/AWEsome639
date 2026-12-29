# Round 73 · 2026-12-30

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/essays.html` | 10458 | 10918 | `160d2e32` |
| `AWEsome639/docs/rounds/round-73.md` | — | 本文件 | — |

`essays.html` 三处：

1. nav 在 Repos 之后插一条 `Colophon`（全站第五页接上这个入口）。
2. 页尾 `Pages:` 行在 repos 之后补一条 `colophon`。
3. `Queue` 四条待写标题之后、footer 之前加一道 `figure.banner`：一块极薄玻璃板沿一条电蓝细线开出五个窄槽，前四道已各嵌一片薄片，第五道空着、槽底刚被一小团薄荷绿照亮（`lbSit80svP`），注写“四道槽都填上了，第五道刚被照亮——队列不是欠账，是下一格已经在等”。

第 3 处是这页原本缺的收口：Queue 下面直接就是页尾，四条待写标题看着像欠条。补这一格以后，四个写完的人与四道已填的槽对上了，空着的那道是下一篇，不是债。

## 为什么

R69 到 R72 已把 map、colophon、stack、repos、projects 五页的页头接出了第四条入口，essays 是六页里的最后一页正文页（剩下 gallery 与四篇 essay 内页、`writing.html`）。essays 这一页只 10.4KB，改动小、风险低，适合与收口那一格一起做。

## 复核

- 基准稿从 raw 拉取：10458（`1d94ef1b…`），与台账一致后动手。
- 构造稿 `c8bd0de9…`；回执 sha 逐字相同、`size` 10918；按 commit `160d2e32` 拉回 `diff` **BYTE_SAME**。
- 线上 `/essays.html` 200。
- 本轮中文长文占比重（首页四张卡、How to read them 四条），推后回拉逐字节相同，未出现 R71 那类常用词等长误写。

## 本轮生图

1 张（`lbSit80svP`，2048×1152）：深炭蓝底，一块极薄半透明玻璃板悬空，板面沿一条极细电蓝线开五个等距窄槽，左四道已各嵌一片薄片，第五道空着但槽底与内壁刚被薄荷绿照亮，左上斜落柔光，右侧大片留白。落 essays 队列后，本地备到 `covers/lbSit80svP.png`（2455018 字节）。`covers/` 现 114 个文件。

与同页 `rLg9rXrNUJ`（四道全空、最右亮）刻意错开：那张是“还没开始”，这张是“四篇已填、第五篇刚被照亮”。

## commit 表

| 短 SHA | 说明 |
| --- | --- |
| `160d2e32` | essays：nav 与页尾接出 Colophon，队列后补已填四槽的一格 |
| 本轮此文件 | `round-73.md` |

## 待办池（变动）

- 划掉：essays 页的 nav 与页尾不认 colophon。
- 仍在：`gallery.html`（34822）nav 未指向 colophon（下一轮单独占一 commit）；四篇 essay 内页与 `writing.html`（29436，脚本生成）未接；主台账 `optimization-log.md` R36–R73 未写入、图片底库标题仍写 83；归档第一步（24155 字节）；主页 README「🕒 每一小时」与实际十五分钟不符、首排「Map-13 pages」徽章过期；`map.html` 的页尾缺 colophon 链。
- blocked：私有仓 `cad2bim-final` 缺 description（连续 54 轮）。

## 下一轮

`gallery.html` 单独占一个 commit（34.8KB，只动 nav 一行）；若预算还有余，开主台账的第一笔：单独建一份 `docs/optimization-log.md` 的 R36–R73 合册，先把三十六轮的缺失补上。

> 外链声明：页内所有图片均为 `aka.doubaocdn.com` 签名短链，有效期约 30 天，到期需逐张替换。
