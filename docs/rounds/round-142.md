# Round 142 · sitemap 收进案页新图，站点仓 README 追到六十五

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/z3BHxD3b5H" alt="三片极薄半透明玻璃竖板立在一条极细电蓝基线上，自左向右逐片降低变薄，最右一片几乎贴地，片顶与片缘浮着一层薄荷绿内壁光" width="880"></p>

<p align="center"><i>三片逐次变矮变薄，最矮那片仍留一线光——一件事做到最省的样子时，往往只剩这一线。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

| 文件 | 前 | 后 | commit |
|---|---|---|---|
| `sitemap.xml` | 17942，16 url / 64 img | 18219，16 url / 65 img | `ece5d57b` |
| `README.md` | 5460 | 5696，“sixty-four”改“sixty-five” | `265ce983` |

两处改动都推在本轮，回拉按 commit sha 逐字节 `cmp` 零差异。

## 为什么

上一轮给 `projects.html` 接上案页卡时带了一张图，页面现为三张，`sitemap.xml` 的 projects 块却只列两张。数字差一看着不要紧，但这一张是页面上排位第三的整幅 band，读者从图搜索进来就会漏掉它。补进后全站图数从 64 变 65。

站点仓 `README.md` 那句“sixty-four images at the last count”是给人读的唯一一处图数，和 sitemap 同源，不能只改一处。顺手在 Images 节插了一张新图：那段文字讲“每页至少一张同语言的封面”，文字旁边给一张实物比讲五条颜色规则管用。

## 复核

- `sitemap.xml` 新增四行（`128a129,132`），`ElementTree` 解析通过，`<url>` 计 16、`<image:image>` 计 65。
- `README.md` 两段：`69a70,73` 插一段图，`71c75` 只换一个词；其余零改动。
- 新写的中文图注：无「与」、无「把」。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `vHIUAsZ15Q` | 极细电蓝长轨上密排半透明玻璃小方片，越右越薄越亮，最右端新插入一片内壁泛薄荷绿 | 站点仓 `README.md` Images 节 |
| `z3BHxD3b5H` | 三片极薄玻璃竖板立在细基线上，自左向右逐片降低变薄，片顶浮薄荷绿内壁光 | 本页页首 |

本轮生图 2 张，已存本地 `covers/`，现 232 张。

## 待办池快照

- **已清**：sitemap 的 projects 块图数与站点仓 README 那个数，两件同轮做完。
- **还欠**：`map.html` 十六页改造（h1、页面清单补 onemore、轮次表补 118–141、两张图注改口、`N1QOvytcVJ` 待落地）；改完再统一徽章 `Map-15 pages` 与主页五入口表口径。
- **还欠**：`now.html` 台账行与最近四轮停在 R137，现已到 R142；图也可一并换。
- **还欠**：索引第 77 行前半句、表体 122–142 行、份数改写。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（需 gh 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `ece5d57b` | sitemap 收进 projects 页新图，图数 65 |
| `265ce983` | 站点仓 README 图数追平，补一张轨道新片 |
