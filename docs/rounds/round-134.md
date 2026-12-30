# Round 134 · 两个仓的 README 各多一节

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/Wvx6acgfR8" alt="A thin translucent glass sheet engraved with three hairline rules, each followed by a shorter note beneath, mint glow at the right end of the top rule" width="880"></p>

<p align="center"><i>三道痕，每道下面跟一小段注——一份题解就这样写成。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

**`oj-solutions/README.md`** 3496 → 4557（commit `2bdf341c`，blob `dde4f900…`；首版 `0d6039cb`）

- 新增一节 **「一份题解长什么样」**：先将三个文件的位置摆出来（正解 / `*_statement.md` / `_archive/`），再用三条 bullet 说清文件头三段注释写什么、`*_statement.md` 为什么不抄题面、为什么一道题只留一份正解。
- 节后接一张新图（`Wvx6acgfR8`：薄玻璃片上刻三道细线痕，每道下面带一小段更短的注痕），图注一句。
- 旧句一字未改：847 / 1249 / 974/984 / 3070 / 508 / 619 / 632 / 2206 / 393 份，全部原样。

**`cad2bim-work/README.md`** 4421 → 4985（commit `0818f954`，blob `522c02e9…`；首版 `ff92de0c`）

- 新增一节 **「想做什么，不想做什么」**：两列表，左侧三条（走完全程可复算 / 八类点云打分让两路线可比 / 撞过的墙写进 issue），右侧三条（不做通用转换器 / 不拿实例匹配凑分 / 不借别家数据），末尾一句「谁更准不看文档，看 `score.py` 的输出」。
- 旧句复原：首版不自觉地将两句旧话的「把」改成了「将」，回拉 `diff` 抓到，同轮以回执 blob 重推，只留新增一节。

## 为什么

上一轮补的是去路（这一页之外）和边界（适用边界），这轮补的是「日常长什么样」：oj-solutions 有人看却没人知道一份题解包含哪几块；cad2bim-work 写得像手册，但没一句自限边界。两节都不重复已有数字，只加结构。

## 复核

- 两个仓回拉后 `git hash-object` 和回执 blob 逐位相同（`dde4f900…`、`522c02e9…`）。
- oj `diff` 只报一处旧句漂字（跳站／跨站），已订正；cad `diff` 最终只余新增十行，旧行零改动。
- 新句用字：cad 新增段用「将」，跟旧句里的「把」共存，不改旧文。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `Wvx6acgfR8` | 一张极薄玻璃片上刻三道细线痕，每道下面带一小段更短的注痕，最上一道右端透薄荷绿 | `oj-solutions/README.md`；本页页首 |

本轮生图 1 张，已存本地 `covers/`，现 216 张。

## 待办池快照

- **已还**：`oj-solutions`、`cad2bim-work` 两个 README 的新段。
- **还欠**：`map.html`（40192）全套十六页改造（h1、§03 清单、§06 标题、轮次表 118–133、两张图注，`N1QOvytcVJ` 待落地）；主页 README 徽章 `Map-15 pages` 和「现 195 张」「到 Round 123」两条计数；索引第 77 行前半句、表体 122–133。
- **blocked**：主台账 41KB；归档只到 R23；`writing.html`（需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `0d6039cb` | oj-solutions README：新增「一份题解长什么样」、一张图 |
| `2bdf341c` | oj-solutions README：旧句「跨站」复原 |
| `ff92de0c` | cad2bim-work README：新增「想做什么，不想做什么」 |
| `0818f954` | cad2bim-work README：旧句复原，只留新增 |
