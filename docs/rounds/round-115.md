# Round 115 · 索引表体补到 114，份数推到七十八

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/54UEmcO17Q" alt="A hair-thin electric-blue baseline carrying a dense row of translucent glass slats rising toward the right, three taller thinner plates standing together at the far right with mint light at their tips, one pale diagonal beam skimming across" width="880"></p>

<p align="center"><i>三片新竖片立在最右，这一页欠下的三行就落在它们脚下。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`docs/rounds/README.md` 27752 → 29615（commit `9e41209a`）：

1. 表体一次补 112、113、114 三行，接在 111 那一行之后。
2. 份数那句「Round 36 到 Round 111，共七十五份」改「到 Round 114，共七十八份」。
3. 表后第一张图的图注「七十五根竖线，最右十九根……」改「七十八根，最右二十二根」。
4. 合并计划第三步推到 `round-114.md`（七十八份）。
5. 页尾 `oPp2oeqhku` 的图注改成「一百一十二、一百一十三、一百一十四」三片。
6. 表区落新图 `54UEmcO17Q`，页尾落新图 `FdklENwNHg`，各带一句图注。

## 为什么

这一页是全网唯一一处「一行一轮」的登记处。R112 之后它停在 111，112、113、114 三轮全是别人替它记的：轮次表记在 `map.html`，段末图记在各自的分轮文件里，索引自己反倒成了最旧的一页。份数与合并第三步的份数也跟着一起偏了两处，所以这一轮将三行、两个份数、两处图注一次收平，不留半页对不上。

## 复核

- 回执 blob `3ca63fb07db1f4420522d64e9677668649016456`、size 29615，与本地 `git hash-object` 现算值**逐位相同**，一次零漂字。
- `<img>` 12 → 14，表体行数 76 → 79，份数七十五 → 七十八，三处口径一致。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `54UEmcO17Q` | 极细电蓝基线上密排半透明玻璃竖片向右渐高，最右三片更高更薄、片顶泛薄荷绿，左上一道极淡斜光 | 索引表区末尾 |
| `FdklENwNHg` | 一条极薄玻璃长托盘内密排细小竖片接近排满，右端空隙后并立三片更亮的薄片、片缘泛薄荷绿，上方一束淡蓝体积光 | 索引页尾 |

两张已备到本地 `covers/`（现 178 个）。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `9e41209a` | 索引表体补 112–114 三行、份数七十八、合并第三步与两处图注同步、接两张新图（27752 → 29615） |

## 待办池快照

- ✅ 索引表体追平到 114、份数推到七十八、合并第三步同步
- ⬜ `map.html` 第 167 行页面清单里 `now.html` 仍写「最近三轮」，需改「最近四轮」
- ⬜ `map.html` 轮次表还止于 112，113、114 两行待补
- ⬜ `sitemap.xml` 尚未收 `JPzDpfxPlc`（now 块）
- ⬜ 主台账 41KB 无部分 patch 接口，R36–R114 均未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ `writing.html` 脚本生成、需后台登录：blocked（第三十二轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 87 轮）
