# Round 122 · sitemap 的 now 块补齐两张新图

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/DUwHWyfhzV" alt="A hair-thin electric-blue baseline crowded with hundreds of translucent glass slats rising slightly toward the right, four taller thinner plates standing together at the far right with mint light at their tops and edges" width="880"></p>

<p align="center"><i>基线上一片接一片排过去，最右四片更高更薄——索引往后要补的就是这四行。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`AWEsome639.github.io/sitemap.xml` 14199 → 14704（commit `cfc89d71`，blob `9bac2f0d…`）：

1. now 块的 `<image:image>` 从 16 组补到 18 组，接上 R121 新落 `now.html` 的 `C63eX5RGAI`（三片错落薄板）与 `1PxF8MEcGD`（细轨挑一枚弧片）。
2. 全篇 `<image:image>` 50 → 52，`<url>` 仍 15，块序未动。

## 为什么

R121 将两张图接进了 `now.html`，但 sitemap 的 now 块仍停在 `33CSjnFFO7`，页上有图、图上无名。搜索引擎只认 `image:loc` 列表里有的那些，页内热链不给索引。这属于上一轮自己欠的账，当轮就还。

## 复核

- 基准：raw `main` 拉回 14199，blob `e06ebd78…` 与台账记录逐位一致。
- 构造：Python 以 `33CSjnFFO7` 那组的 `<image:title>` 行作锚点（`assert count==1`），在其后插入两组；本地 14705、blob `8aa43f4a…`。
- 推送：`cfc89d71` 回执 14704、blob `9bac2f0d…`，比本地少 1 字节。
- 回拉：按 commit sha 拉回 `diff`，唯一差异是文件末尾换行（线上无尾换行），报 **SITEMAP-IDENTICAL**；`ElementTree` 解析 XML-OK；`<image:image>` 52 / `<url>` 15；`wUiolFZis6`（R120 修过的那条首页短链）仍 1；两张新图各 1。

## 生图清单

两张图都不进 sitemap 图片列表（sitemap 只列页面内已存在的图），本轮归宿是本记录页：

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `DUwHWyfhzV` | 极细电蓝基线上密排上百片半透明玻璃竖片、向右微升，最右四片更高更薄、片顶片缘透薄荷绿，左上淡斜光 | 本页页首 |
| `1Z28Qp6uUk` | 一叠半透明玻璃薄片如书页微微扇开、每片刻着极细平行线痕，最上一片边缘与内壁透薄荷绿，右上淡蓝体积光 | 本页中段 |

<p align="center"><img src="https://aka.doubaocdn.com/s/1Z28Qp6uUk" alt="A stack of paper-thin translucent glass sheets fanned slightly like book pages, each scored with fine parallel lines, the topmost sheet edged and lit mint under a soft pale beam" width="880"></p>

<p align="center"><i>一叠薄片扇开，最上一片边沿泛绿——每轮多一层，厚度就是这么攒出来的。外链为 30 天签名票据，到期需替换。</i></p>

两张已备到本地 `covers/`，现 193 个。

## 本轮没动但还在账上

- `docs/rounds/README.md` 32848：表体止于 117，**118–121 四行未补**、份数仍写八十一（实际已 86 份）；下一轮优先。
- 主页 README 18888（计数一百一十三、「到 Round 113 为止」）。
- 主台账 41KB / 归档 20610 / `writing.html` / `cad2bim-final` description——四条结构性 blocked 未动。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `cfc89d71` | sitemap 的 now 块补 R121 两张图，`<image:image>` 50 → 52 |
