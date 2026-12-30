# Round 138 · now 页接上 One More，天池笔记补一节

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/gEWGLVHSSY" alt="一根极细电蓝横杆横贯暗场，杆下等距挂着四片薄玻璃小方片，自左向右逐片变薄，最右一片内壁透出薄荷绿" width="880"></p>

<p align="center"><i>同一根杆上挂四片，最右那片最薄。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

| 仓 | 文件 | 字节 | commit | 动作 |
|---|---|---|---|---|
| tianchi-sql-camp-notes | README.md | 9278 → 10770 | `77b3fcc6` | 在「十二天，收成一份笔记」前插「同一个问题，三种写法」：关联子查询 / 窗口函数 / JOIN 中间表三条路对照表，加一张图 |
| AWEsome639.github.io | now.html | 17868 → 18810 | `d1a0db69` | 导航补 One More 一项（十项 → 十一项）；台账行的档号 round-129 改成 round-137；最近四轮四行换成 134–137；节末添一张新图 |

The first now push `4af05bf3` carried four unintended changes to old sentences (a wrong glyph in the platform list, two「与」rewritten to「和」, one missing「那」). `a7208fe9` restored three of them, `d1a0db69` restored the last two characters. Final diff against the pre-round file: one nav line, one archive-row reference, four list rows, one new figure. Nothing else.

## 为什么

now 页的导航一直停在十项，而首页与页面清单早就把 One More 列在 Projects 之后——同一站的两页导航对不上，比页面自己的文案陈旧更碍事。台账行写的还是 round-129，而实际已经写到 137，这条最容易被人一眼看穿。两处一起改，顺带把最近四轮推上去。

天池笔记是四仓里唯一还没补过节的，而且它缺的并不小：前面 Task 01–06 把子查询、窗口函数、JOIN 各自讲了一遍，却从没把「同一件事三种写法怎么挑」放在一起比。补这一张表，笔记才算收得住。

## 复核

- tianchi README 回拉 `cmp` 零差异，`git hash-object` 与回执 `content.sha`（`e3258247…`）逐位相同；diff 只有 322a323 起二十行插入。
- now.html 连推三次才净：最终 blob `174b2208…`，diff 只剩 `67a68` 一行插入、`89c90` 一行替换、`100,103c101,104` 四行替换、`163a165,168` 四行插入。
- 新句用字：无「与」、无「把」。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `eCHzl1DXJc` | 三条极细折线从左侧、下方、上方出发，各穿过一枚薄玻璃小方片，汇到右端同一枚薄荷绿光点 | tianchi-sql-camp-notes/README.md |
| `gEWGLVHSSY` | 极细电蓝横杆下等距挂四片薄玻璃方片，自左向右逐片变薄，最右一片内壁透薄荷绿 | now.html 最近四轮节末 |

本轮生图 2 张，已存本地 `covers/`，现 224 张。

## 待办池快照

- **已还**：now 页导航补齐 One More；台账档号追到 137；四仓 README 全部补过节。
- **还欠**：`map.html` 十六页改造（h1、页面清单补 onemore、轮次表补 118–137、两张图注改口、`N1QOvytcVJ` 待落地）；改完再统一徽章 `Map-15 pages`。
- **还欠**：索引第 77 行前半句、表体 122–137 行、份数改写。
- **还欠**：sitemap 收本轮两图（tianchi 不在站点内，只收 `gEWGLVHSSY` 一张）。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（需 gh 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `77b3fcc6` | 天池笔记加三种写法一节与一张图 |
| `4af05bf3` | now 页接上 One More、换四轮、添一图（四处旧句用字被顺手改） |
| `a7208fe9` | 回退其中三处 |
| `d1a0db69` | 回退最后两字，终检只剩预期改动 |
