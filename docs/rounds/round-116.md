# Round 116 · now 换到 112–115，份数推到七十八

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/msUG4y0RtL" alt="A hairline electric-blue baseline carrying about twenty translucent glass slats rising toward the right, the last four taller and thinner with mint light at their tips, one faint diagonal beam skimming from the upper left" width="880"></p>

<p align="center"><i>二十片往右逐片升高，最右四片就是刚站齐的四行。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`now.html` 13955 → 15103（commit `cbb08a11`）：

1. 「最近四轮」整段换成 112、113、114、115 四行，链接逐字对着 `docs/rounds/round-112.md` 到 `round-115.md`。
2. 「四件在动的」里台账那条的「七十七份」改「七十八份」。
3. 「还欠着的」两条 blocked 计数续推：三十二轮、八十七轮。
4. 接两张新图 `msUG4y0RtL`、`33CSjnFFO7`，各带一句图注，落在「最近四轮」段末。

## 为什么

R114 将这一页换到 109–112 之后，R113、R114、R115 三轮又落地了，页面上的四行已经落后三轮。份数与 blocked 计数是同一张表里的三个数字，只动一个会互相矛盾，所以一轮收平：四行、一个份数、两个计数。两张图一张讲「四行站齐」，一张讲「站上这一页与索引那一页互相对上」，各自只出现一次。

## 复核

- 回执 blob `53b633b08b68b73161f5b7cddb526d9bf0a7338b`、size 15103，与本地 `git hash-object` 现算值**逐位相同**，一次零漂字。
- `figure.banner` 与 `<img>` 同增两处，14 → 16，一一对应。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `msUG4y0RtL` | 极细电蓝基线上约二十片半透明玻璃竖片向右渐高，最右四片更高更薄、片顶泛薄荷绿，左上淡斜光 | now「最近四轮」段末 |
| `33CSjnFFO7` | 两片极薄玻璃方片一前一后错开，中间窄缝透薄荷绿，脚下一条极短电蓝细线 | now「最近四轮」段末（紧随上一张） |

两张已备到本地 `covers/`（现 180 个）。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `cbb08a11` | now 换 112–115 四行、份数七十八、blocked 32/87 续推、接两张新图（13955 → 15103） |

## 待办池快照

- ✅ now 的四行与份数、blocked 计数一轮收平
- ⬜ `map.html` 第 167 行页面清单里 `now.html` 仍写「最近三轮」，需改「最近四轮」
- ⬜ `map.html` 轮次表还止于 112，113、114、115 三行待补
- ⬜ `sitemap.xml` now 块尚未收 `JPzDpfxPlc`、`msUG4y0RtL`、`33CSjnFFO7` 三张
- ⬜ `docs/rounds/README.md` 表体还止于 114，115 一行待补
- ⬜ 主台账 41KB 无部分 patch 接口，R36–R115 均未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ `writing.html` 脚本生成、需后台登录：blocked（第三十二轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 87 轮）
