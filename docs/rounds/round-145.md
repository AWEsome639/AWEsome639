# Round 145 · sitemap 收进 R144 新图，dsc 补一节记账闸

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/x4E3roSxAw" alt="极细水平长槽内等距嵌着一排薄玻璃方片，右端刚补进最后一枚更薄的方片，边缘和槽底透薄荷绿" width="880"></p>

<p align="center"><i>长槽右端刚补进最后一枚，更薄，也透光——欠的图补上，索引才完整。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

| 文件 | 前 | 后 | commit |
|---|---|---|---|
| 站点仓 `sitemap.xml` | 18737 | 18959 | `6e293971` |
| `data-science-competitions/README.md` | 4655 | 5755 | `4beb28b4` |

sitemap 的 essays 块补上 `3a6UVDEHyR`，全站图数 67 → 68；`cmp` 只报末行换行差异（线上 18959、本地 18960），属服务端吞掉尾换行，渲染无害。dsc 的 README 首推 `0cb2bea6` 将「抄」打成「拄」（两处，字节数相同、`wc -c` 看不出），同轮 `4beb28b4` 订正后 `diff` 只剩该行。

## 为什么

上一轮将 `3a6UVDEHyR` 落进了 `essays.html`，但 sitemap 的 essays 块还停在以前三家图的计数——图进了页面却没进索引，等于搜索引擎侧少一条记录。这一条欠账小，先清掉。

dsc 那个仓讲的是「分数从哪来」，但没讲「一场比赛怎么才有资格进清单」。补一节三道闸（有没有脚本 / 分数抄哪里 / 同一场几个版本），正好接在「分数从哪里来」后面。

## 复核

- sitemap：68 个 `image:image` 块、16 个 `url`，`ElementTree` 解析通过；按 commit sha 回拉比对，除尾换行零差异。
- dsc：新增一节 + 一张图 + 图注，其余一段未动；两轮之后 `diff` 只剩订正那一行。
- 新写文案：不混「与」、不混「把」；旧句原样。

## 生图清单

| 尾号 | 画面 | 落在哪里 |
|---|---|---|
| `hBR8HfykrU` | 三座极薄玻璃闸门立在细基线上，薄玻璃正穿过第三座，第三座内壁和薄片边缘透薄荷绿 | `data-science-competitions/README.md` 新节末 |
| `x4E3roSxAw` | 极细水平长槽内等距嵌一排薄玻璃方片，右端刚补进最后一枚更薄的方片，边缘和槽底透薄荷绿 | 本页页首 |

## 待办池快照

- **已清**：sitemap essays 块欠 `3a6UVDEHyR` 这一项。
- **新账**：站点仓 `README.md` 的「sixty-seven images」该改 sixty-eight，下一轮顺手。
- **还欠**：`map.html` 十六页改造（h1、页面清单补 onemore、轮次表补 118–144、两张图注改口、`N1QOvytcVJ` 待落地），徽章 `Map-15 pages` 与主页五入口表口径等它落地后一起改。
- **还欠**：`docs/rounds/README.md` 第 77 行前半句、表体 122–144 行、份数改写。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（需 gh 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `6e293971` | sitemap essays 块收 `3a6UVDEHyR`，68 图 |
| `0cb2bea6` | dsc README 补「怎么记进清单」+ 一图（首推，带错字） |
| `4beb28b4` | dsc README 错字订正（抄） |
