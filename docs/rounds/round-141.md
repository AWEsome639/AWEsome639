# Round 141 · projects 接上 One More 案页，全站十六页口径再收一处

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/HQt9zKYfm4" alt="一排半透明玻璃薄竖片立在极细亮蓝基线上，靠右七片略高、片顶各有一道更亮刻痕，一道细弧扫过这七片顶端" width="880"></p>

<p align="center"><i>右端七片比其余高一线，上一轮补进去的就是最右那一片。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

`projects.html` 17662 → 18692，commit `9048191e`，回拉 `diff` 只有七处，全是本轮预定的：

| 位置 | 改了什么 |
|---|---|
| 导航 | 在 Projects 后补上 One More，和其余页面同一顺序 |
| Shipped 节 | 新增一张案页卡，指向 `onemore.html`；后面接一张新图 |
| 站点仓描述 | fifteen pages → sixteen pages，并补上 One More case page 这个名目 |
| 网格图注 | 十五页 → 十六页 |
| 页脚页列 | 在 projects 后补一个 one more |
| JSON-LD | 站点仓那段描述改 sixteen pages，其余实体不动 |

## 为什么

前面九轮将 onemore 接进了 index、404、repos、now、站点仓 README，却一直没碰 projects。这一页是列全部仓的那一页，One More 的案页不在上面，等于读者从仓列表走进不去。

案页卡没有另起一节，而是摆在 Shipped 的头一张之后：它描述的不是仓，是仓旁边的那张说明页，位置放得太靠后反而被当成仓库看。

## 复核

- 回拉按 commit sha，18692 字节，blob `4f2346b4…`，和回执一致。
- `diff` 对上一版：`82a83`、`110a112,122`、`207c219`、`219c231`、`229c241`、`235c247` 六段，无其它改动。
- 新写的两句中文图注：无「与」、无「把」。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `YVied4XzQs` | 一排半透明玻璃面板立在细线上，其中一片向外翻开、露出后面一层更亮的薄片，翻开那片片缘内壁透薄荷绿 | `projects.html` Shipped 节后 |
| `HQt9zKYfm4` | 一排玻璃薄竖片立在细基线上，靠右七片略高、片顶各有一道更亮刻痕，一道细弧扫过顶端 | 本页页首 |

本轮生图 2 张，已存本地 `covers/`，现 230 张。

## 待办池快照

- **新欠**：`projects.html` 刚多了一张图，sitemap 的 projects 块还只列两张，图数会从 64 变 65；站点仓 README 那句 sixty-four 同轮跟改。两件事放同一轮做，不拆。
- **还欠**：`map.html` 十六页改造（h1、页面清单补 onemore、轮次表补 118–140、两张图注改口、`N1QOvytcVJ` 待落地）；改完再统一徽章 `Map-15 pages`。
- **还欠**：索引第 77 行前半句、表体 122–140 行、份数改写。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（需 gh 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `9048191e` | projects 接上案页入口，页面数改十六 |
