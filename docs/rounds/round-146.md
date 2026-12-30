# Round 146 · 站点仓 README 追平图片计数，补一节「一次改动落在四处」

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/DzXBmtquHJ" alt="两片半透明玻璃竖片一高一低错开立在极细基线上，一根发光丝线自左侧穿入再从右侧穿出，后一片的侧缘和内壁透薄荷绿" width="880"></p>

<p align="center"><i>一根线穿过两片才到目的地，一处改动也要穿过四个地方才算落完。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

| 文件 | 前 | 后 | commit |
|---|---|---|---|
| 站点仓 `README.md` | 5697 | 6749 | `67c08534` |

两件事：将 `sitemap.xml` 那段里手写的「sixty-seven images at the last count」改成 sixty-eight（上一轮 sitemap 已收进 `3a6UVDEHyR`，全站 68 图）；在 sitemap 段和「Regenerating the writing index」之间新开一节 `## Where a change lands`，四条顺序写清一次改动要穿过哪四个地方（页面本体 / sitemap 的 `image:loc` / 这段手写计数 / `covers/` 和 `docs/rounds/`），节末配一张新图。

另：本轮开头先将 `round-145.md` 里自己新写的一处「与」订正为「和」（`1de6029b`，字节数仍 3145）。

## 为什么

计数是这一套流程里唯一没人校验的数字。`--check` 管的是 note 数量，`ElementTree` 管的是 XML 合法性，`sitemap` 自己能数出 68，而 README 里那个英文数字只能靠人盯。上一轮刚因为漏改它记了一笔新账，这轮将它补上，顺手将这四步写成明文——下次再漏，漏在哪一步能一眼定位。

## 复核

- 按 commit sha 回拉：6749 字节，blob `0b232f15`，和本地 `cmp` 零差异。
- `grep sixty` 只剩一处 `sixty-eight`，没有残留旧数。
- 新增一节只插入、未改动旧文任何一行。
- 新写文案不混「与」、不混「把」。

## 生图清单

| 尾号 | 画面 | 落在哪里 |
|---|---|---|
| `Q1AAq0I7Me` | 一条电蓝细导轨上等距立四片玻璃竖片，四道弧线从左向右逐片串起，最右一片顶边和内缘透薄荷绿 | 站点仓 `README.md` 新节末 |
| `DzXBmtquHJ` | 两片半透明玻璃竖片一高一低错开立在极细基线上，一根发光丝线自左侧穿入再从右侧穿出，后一片的侧缘和内壁透薄荷绿 | 本页页首 |

## 待办池快照

- **已清**：站点仓 `README.md` 图片计数落后一格（67 → 68）。
- **主账**：`map.html` 十六页改造仍未开工（h1、§03 页面清单补 onemore、§06 轮次表 118–145、两张图注改口、`N1QOvytcVJ` 待落地），徽章 `Map-15 pages` 和主页五入口表口径等它。
- **还欠**：`docs/rounds/README.md` 第 77 行前半句、表体 122–145 行、份数、底库注；`now.html` 最近四轮仍停在 139–142。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（需 gh 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `1de6029b` | `round-145.md` 用字订正（与→和） |
| `67c08534` | 站点仓 README：计数 67→68，新增 Where a change lands + 一图 |
