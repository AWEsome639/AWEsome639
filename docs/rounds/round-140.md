# Round 140 · sitemap 收进 now 页新图，站点仓 README 跟到六十四

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/XNxthHhqjK" alt="一条极细亮蓝水平长轨横贯暗场，轨上密排许多极小的薄玻璃小方片，靠右端新插入的一枚更亮、内壁透薄荷绿" width="880"></p>

<p align="center"><i>一长轨上整排小片，右端那枚是这一轮插进去的。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

| 仓 | 文件 | 字节 | commit | 动作 |
|---|---|---|---|---|
| AWEsome639.github.io | sitemap.xml | 17674 → 17942 | `03a4da6a` | now 块末插进 `gEWGLVHSSY` 一条图记录；图数 63 → 64，url 仍为 16；XML 用 ElementTree 校验通过 |
| AWEsome639.github.io | README.md | 5461 → 5460 | `10e2689a` | sitemap 那句的 sixty-three 改成 sixty-four |

sitemap 首次推送是 `146f0ab6`，首页那张图的旧标题「右端刚补进一片」被写成「补入」。回拉 `cmp` 抓到这一处一字之差，`03a4da6a` 恢复原文重推，终检 `cmp` 和本地目标版零差异，blob `56fa0d61…`。

## 为什么

上一轮把 `gEWGLVHSSY` 落进了 now 页，sitemap 还停在六十三张——搜索引擎那边的图和页面实际图各算一套，这种事不修，往后每落一张都会多欠一笔。

README 那句数字写得很死（「sixty-four images at the last count」），它就只能跟着 sitemap 一起改；两边同轮改，才不会出现一个说六十三、一个列六十四。

## 复核

- sitemap：回拉后 `cmp` 零差异，`git hash-object` 与回执 `content.sha`（`56fa0d61…`）逐位相同，17942 字节；`<image:image>` 计 64、`<url>` 计 16，XML 可解析。
- README：与上一版只差一处，`71c71` 一行替换，其余零改动，blob `1d314de0…`。
- 台账新句用字：无「与」、无「把」。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `XNxthHhqjK` | 一条极细亮蓝水平长轨上密排许多极小玻璃小方片，靠右端新插入的一枚更亮、内壁透薄荷绿 | 本页页首 |

本轮生图 1 张，已存本地 `covers/`，现 228 张。

## 待办池快照

- **已还**：sitemap 收 `gEWGLVHSSY`，图数已到 64；README 上的数字跟上。
- **还欠**：`map.html` 十六页改造（h1、页面清单补 onemore、轮次表补 118–139、两张图注改口、`N1QOvytcVJ` 待落地）；改完再统一徽章 `Map-15 pages`。
- **还欠**：索引第 77 行前半句、表体 122–139 行、份数改写。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（需 gh 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `146f0ab6` | sitemap 收图（首页旧标题一字被顺手改） |
| `03a4da6a` | 恢复旧标题原文，终检零差异 |
| `10e2689a` | 站点仓 README 图数改六十四 |
