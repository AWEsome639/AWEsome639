# Round 127 · sitemap 将 onemore.html 收进去

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/lxRDyKsLes" alt="Two staggered rows of thin translucent glass plates standing on one hairline electric-blue line, the rear row a line higher, the last plate in each row thinner, taller and edge-lit mint, a faint blue beam from the upper right" width="880"></p>

<p align="center"><i>两列错开，后一排高一线——站里多一页，就是这么加进去的。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

`AWEsome639.github.io/sitemap.xml` 14704 → 15632（commit `45c496f9`，blob `11c166eb…`）：

- **新增 `onemore.html` 条目**：第十五条 url 变十六条。`changefreq` monthly、`priority` 0.8，带两张自身图（`xt2itg2m8G`、`g9jeXS651b`）。新页上线后第一次进入搜索引擎可见范围。
- **now 块补 `Mk17qJfXJz`**：R125 加进 `now.html` 的图一直没收。现在 now 块 18 -> 19 图，和页面实际 19 `img` 对齐。
- 合计：`<url>` 15 -> 16、`<image:image>` 52 -> 55。

## 为什么

上一轮建了 `onemore.html`，但站点地图里没有它——搜索引擎只能从导航爬进去。这轮先补地图，导航和页面清单的接驳放到下两轮。

## 复核

- 推送前：Python 在线上原文上做两处字符串替换（`assert count==1`），`ElementTree.parse` 过，16 url / 55 img。
- 推送后：按 commit sha 回拉 15632 字节，和本地 `new-sitemap.xml` 逐行 `diff` **零行差异**，唯一差别是线上多一个尾换行（15631 -> 15632）。
- 回执 blob `11c166eb…` 和回拉重算的 blob 逐位相同。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `lxRDyKsLes` | 一道极细电蓝基线上前后错开两列半透明玻璃薄竖片，后排高一线，两列末端各一片更薄更高、片顶片内壁透薄荷绿，右上淡蓝体积光 | 本页页首 |
| `8DCnDmfBlU` | 三道极细电蓝同心薄弧叠在一起缝口均匀，最内一道内壁画过一小段薄荷绿柔光，右下淡体积光 | 本页中段 |

两张已备到本地 `covers/`，现 204 个。

<p align="center"><img src="https://aka.doubaocdn.com/s/8DCnDmfBlU" alt="Three hairline electric-blue concentric arcs nested with even gaps, one short segment of the innermost arc glowing mint, one faint beam sweeping in from the lower right" width="880"></p>

## 待办池快照

- **已还**：`sitemap.xml` 未收 onemore.html；`sitemap.xml` now 块缺 R125 一图。
- **还欠**：`onemore.html` 接进 `index.html` / `map.html` / `repos.html` 的导航和页面清单（四处「十五页」口径要同口径改成十六）；索引表体第 77 行半句；`map.html` 轮次表 118–125 八行。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（脚本生成，需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `45c496f9` | `sitemap.xml` 收 onemore.html（第 16 条 url）和四张新图 |
