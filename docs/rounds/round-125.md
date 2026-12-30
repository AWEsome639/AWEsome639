# Round 125 · now 推到 121–124，台账句改为写到 round-124

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/Mk17qJfXJz" alt="Three staggered columns of thin translucent glass standing on one hairline electric-blue baseline, the rightmost tallest and thinnest with mint light along its top and edge, one faint diagonal beam from the upper left" width="880"></p>

<p align="center"><i>三列薄片错开立在同一条细线上，最右一列最高最薄——站上记四行，索引里也记四行，错开的节就是两边差的那几步。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

`AWEsome639/AWEsome639.github.io/now.html` 16145 → 16805（commit `ae538fe2`，blob `8db1dac4…`）：

1. 「最近四轮」四行由 117–120 换成 121、122、123、124，每行带 `docs/rounds/round-12x.md` 链接与一句话摘要。
2. 「四件在动的」台账那条由「八十五份单轮记录加一份索引」改为「一轮一份单轮记录，现写到 `round-124.md`，另有一份索引」——不再写容易过时的总份数。
3. 「最近四轮」末接一张本轮新图（`Mk17qJfXJz`），`<img>` 由 18 增到 19，`figure` 同样 19。

## 为什么

上一轮补了主页 README 的轮次计数，但站上这页还停在 120——它是全站自称“跟轮次一起改”的那一页，停得最久会最先被看出。本轮先将四行追到 124，顺手把句子里那个会一直过时的总数换成指向具体文件名。

## 复核

- 基准：raw `main` 拉回 16145，blob `84f41e72…` 与台账逐位一致。
- 构造：Python 三处 `replace`，每处 `assert count==1`；本地 16805、blob `8db1dac4…`。
- 推送：`ae538fe2` 回执 16805、blob `8db1dac4…`，与本地逐位相同（零漂字、无末尾换行差）。
- 页面结构未动：nav 仍 10 项、`<section>` 仍 4 个，全文「把」0。

<p align="center"><img src="https://aka.doubaocdn.com/s/khZFGHmjFY" alt="A hairline electric-blue beam crossing the frame, two paper-thin translucent glass rings hanging beneath it, the larger one edged with mint light along its inner wall" width="880"></p>

<p align="center"><i>细横梁下挂着两枚薄环，一大一小，大的那枚内壁泛薄荷绿——四行只留最新的，旧的就这么被顶走。外链为 30 天签票，到期需替换。</i></p>

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `Mk17qJfXJz` | 一道极细电蓝基线上三列半透明玻璃薄片错开立着，最右一列最高最薄、片顶片缘透薄荷绿，左上淡斜光 | `now.html` 最近四轮节末 |
| `khZFGHmjFY` | 一道极细电蓝横梁下挂着两枚极薄半透明玻璃圆环，一大一小前后错开，较大那枚内壁一段弧透薄荷绿，左下右上淡体积光 | 本页中段 |

两张已备到本地 `covers/`，现 199 个。

## 待办池快照

- **已还**：now 最近四轮追到 124；台账句不再写会过时的总份数。
- **还欠**：索引表体第 77 行那半句（下次动此页时按 `2f27f918…` 原文补回）；`map.html` 轮次表止于 117（118–124 七行）；`sitemap.xml` 未收 122–125 新图（新图均落在记录页）。
- **blocked**：主台账 41KB（无局部 patch，连续约九十轮）；归档只到 R23（R24–R31 需单独占一轮）；`writing.html`（脚本生成，需 `gh` 登录）；`cad2bim-final` 缺 description（MCP 无此接口）。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `ae538fe2` | now 最近四轮推到 121–124、台账句改指 `round-124.md`、补一张新图 |
