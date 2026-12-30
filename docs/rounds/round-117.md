# Round 117 · sitemap 的 now 块补齐到四十九图

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/tEnVpyIRr8" alt="A hairline translucent glass strip suspended horizontally, its upper edge scored with about twenty fine parallel notches, the last four longer and brighter with mint light on their inner walls, one faint electric-blue line running beneath" width="880"></p>

<p align="center"><i>一条长带上的刻痕，最右四道刚加上去。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`sitemap.xml` 13175 → 13913（commit `e5b567f4`）：

1. `now.html` 那一块补入三张图：`JPzDpfxPlc`（R114 落地却一直没进 sitemap）、`msUG4y0RtL`、`33CSjnFFO7`（R116 刚落地的两张）。
2. 三条 `<image:title>` 按页面图注重写一句中文描述，与 `now.html` 里的 alt 一一对得上。
3. 其余十四个 url 块、四十六张旧图一字未动。

图数 46 → 49，`<url>` 仍 15。

## 为什么

sitemap 是站点唯一一份「这台机器读得懂的目录」，页面上了图它没跟上，等于图的索引只做了一半。`JPzDpfxPlc` 是 R114 就落地的旧账，跨了三轮；R116 的两张又叠上来。这一轮一次收齐，让 now 块的图数与 `now.html` 的十六处 `img` 对齐（其中三处是同一张重复引用，实际不重复的图正好十三张）。

<p align="center"><img src="https://aka.doubaocdn.com/s/duMdnFUwUh" alt="Three hairline electric-blue lines running parallel across a dark field, each ending at a thin translucent glass pane standing upright, the three panes rising in height toward the right, the tallest and thinnest edged in mint, a soft pale-blue light sweep above" width="880"></p>

<p align="center"><i>三条线各接一片，右边那片最高最薄——一份 sitemap，一份页面，一份轮次记录，三处终于对上。外链为 30 天签名票据，到期需替换。</i></p>

## 复核

- 回执 blob `9eb36fcebb47e77800afdf1320ef9659ee451960`、size 13913，与本地 `git hash-object` 现算值**逐位相同**，一次零漂字。
- Python `xml.etree.ElementTree` 解析通过，XML-OK；`<image:image>` 计数 49。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `tEnVpyIRr8` | 一条极薄半透明玻璃长带水平悬着，上沿密布约二十道极细平行刻痕，最右四道更长更亮、内壁透薄荷绿，带下一道极细电蓝线托底 | 本记录页首 |
| `duMdnFUwUh` | 三道极细电蓝水平线平行排开，右端各接一片竖立玻璃薄片，三片依次增高、最右最高最薄且边缘透薄荷绿，上方淡蓝体积光 | 本记录页中段 |

两张已备到本地 `covers/`（现 182 个）。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `e5b567f4` | sitemap 的 now 块补入 `JPzDpfxPlc`、`msUG4y0RtL`、`33CSjnFFO7` 三图，46 → 49 图（13175 → 13913） |

## 待办池快照

- ✅ sitemap now 块补齐三张图，图数 49
- ⬜ `map.html` 第 167 行页面清单里 `now.html` 仍写「最近三轮」，需改「最近四轮」
- ⬜ `map.html` 轮次表止于 112，113、114、115、116 四行待补；轴图图注「最新十八行」待改
- ⬜ `docs/rounds/README.md` 表体止于 114，115、116 两行待补
- ⬜ `docs/rounds/README.md` 与 `map.html` 尚未收 `tEnVpyIRr8`、`duMdnFUwUh`
- ⬜ 主台账 41KB 无部分 patch 接口，R36–R116 均未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ `writing.html` 脚本生成、需后台登录：blocked（第三十三轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 88 轮）
