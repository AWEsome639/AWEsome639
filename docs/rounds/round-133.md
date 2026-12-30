# Round 133 · 两个业务仓的 README 各补一段

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/hNBIqyv242" alt="A grid wall of thin glass tiles, one tile pulled out and leaning in front with a mint glow inside" width="880"></p>

<p align="center"><i>整面墙一格一格，抽出来的那一格就是读者点开的那一款。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

**`one-more/README.md`** 7934 → 8956（commit `effe68d1`，blob `000e29e4…`；首版 `9208a2dc` 8965）

- 「关于数量」之后插一张新图（`hNBIqyv242`：玻璃方片网格墙，右下一格被抽出斜搁在墙前），图注一句。
- 新增一节 **「这一页之外」**：四行表（专页 `onemore.html` / Gallery / Repos / issues `#3`、`#4`），末尾一句按场景分流：先看一屏图去 Gallery，要核数字口径去专页，找别的仓去 Repos。仓库页终于不再是个孤岛。
- 旧句一字未动：394 / 143 / 18 / 448 / 22 款局域网 / 143 成就 / MIT / 邀请码，全部原样。

**`underwater-writeup/README.md`** 2738 → 3390（commit `16d0740f`，blob `f923c39e…`；首版 `2d9caae0` 3408）

- 新增一节 **「结论的适用边界」** 三条：成立的前提（目标矩可从常数基线反解、提交的只是一个常数平移）、不成立的地方（预测不再是常数时，平移只改均值）、还悬着的一处（正文 0.7950 和 notebook 里 0.795607712 未对齐）。
- 收尾一句阅读指引。所有数（0.10 / 0.1494 / 0.25 / 0.1301 / 0.2090 / 0.2438 / -0.1137 / 0.7889 / 0.7950 / 0.7910）全部照旧文引，未新造一个。

## 为什么

上一轮将 sitemap 收干净了，这轮换到仓库侧。两个 README 都属于「内容已很多、但读者不知道下一步去哪」的类型：one-more 读完特性、数字就断了，没任何去路；underwater 那段英文结论密度高，没一句边界声明。补的都是入口、边界，不动原有数字。

## 复核

- 两个仓都回拉后 `git hash-object` 和回执 blob 逐位相同（`000e29e4…`、`f923c39e…`）。
- `diff` 均只有插入段：one-more 多 19 行、underwater 多 8 行，旧行零变化。
- 新句用字：首版混进了一处「与」、一处多余空格，同轮以回执 blob 重推订正；终版 underwater 的「与」「把」计数均为 0。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `hNBIqyv242` | 一面玻璃方片排成网格墙，右下一格被抽出斜搁在墙前，那一格内壁透薄荷绿光 | `one-more/README.md`；本页页首 |

本轮生图 1 张，已存本地 `covers/`，现 215 张。

## 待办池快照

- **已还**：`sitemap.xml` 八张图；one-more 和 underwater 两个 README 的去路、边界。
- **还欠**：`map.html`（40192）全套十六页改造；主页 README 徽章 `Map-15 pages` 和「现 195 张」「到 Round 123」两条计数；索引第 77 行前半句、表体 122–132；`oj-solutions`、`cad2bim-work` 两个 README 还没补新段。
- **blocked**：主台账 41KB；归档只到 R23；`writing.html`（需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `9208a2dc` | one-more README：新增一节「这一页之外」、一张新图 |
| `effe68d1` | one-more README：新句用字订正 |
| `2d9caae0` | underwater README：新增「结论的适用边界」 |
| `16d0740f` | underwater README：收尾一句订正 |
