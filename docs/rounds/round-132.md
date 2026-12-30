# Round 132 · sitemap 收齐四轮八张图

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/MrJPYCwcRA" alt="A hairline electric-blue rail whose right end holds eight narrow slots, each filled with a thin upright glass plate rising slightly to the right" width="880"></p>

<p align="center"><i>八片新插进槽里，一道不多、一道不少。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

`AWEsome639.github.io/sitemap.xml` 15632 → 17674（commit `c2bc3d67`，blob `4ce017e5…`）：

- **index 块补两张**：`wvZSh6NTTX`（一片被抽出悬空）、`GX0Dl1grWI`（右端刚补进一片新片）。这两张 R128 就上了首页，sitemap 里一直没写。
- **now 块补两张**：`Q8f3m6fDGV`、`v1ZFDnzUjQ`，接在 `Mk17qJfXJz` 后面。
- **onemore 块补两张**：`Hy31xXrP7H`（最右那道空槽）、`xnHdwZEbaw`（四条进路汇到同一片玻璃），接在 `g9jeXS651b` 后面。
- **repos 块补两张**：`V6vk4jd7yL`（一矮一高两片）、`hJ4qjv0WOb`（斜向扇开），接在 `nR5aBgcqsE` 后面。
- `<url>` 仍是 16 条，`<image:image>` 从 55 张增到 63 张；剩下八张就是这四轮的全部新图。
- 新增的八条 `image:title` 全是描述画面的中文句，写的时候用「、」和「和」，没混进「与」。旧块的标题一字未动。

## 为什么

前四轮（R128 到 R131）将八张图挂上了页面，却只有 `round-NN.md` 记着，`sitemap.xml` 一直停在 55 张。图片搜索这条入口于是只指得到旧图。这一轮不动正文、只动索引，能一次落干净、残页风险最低。

`map.html` 那笔仍在（40192，h1 还是十五页、轮次表止于 117），这轮没碰——先做完手上能一次做对的。

## 复核

- 回执 size 17674、blob `4ce017e58ce266be965f491eb823fb86e565caba`；回拉后 `git hash-object` 逐位相同。
- Python `ElementTree` 解析通过：`<url>` 16 条、`<image:image>` 63 张，无重复尾号。
- 和旧版 `diff`：四段纯插入，共 32 行，零改旧行；表尾 `</urlset>` 和尾换行跟上版一致。
- 事实未动：355 / 420 / 12 / v2.0.1 / 394·18·143 / 84 / 121 / 66 / 16 页，全未触及。

## 生图清单

| 尾号 | 画面 | 这轮落在哪 |
|---|---|---|
| `MrJPYCwcRA` | 一道极细电蓝导轨右端八个薄玻璃插槽，每槽刚插一片竖片，向右逐片略高 | 本页页首 |
| `N1QOvytcVJ` | 一条极薄玻璃长带右端刚接长一小段，新段更薄更亮，接缝一道细电蓝线，内壁透薄荷绿 | 本页中段；下一轮带进 `map.html` |

两张已存本地 `covers/`，现 214 张。

<p align="center"><img src="https://aka.doubaocdn.com/s/N1QOvytcVJ" alt="A thin translucent glass band whose right end has just been extended by a short, brighter, thinner segment with a mint glow at the seam" width="880"></p>

## 待办池快照

- **已还**：`sitemap.xml` 差八张图这条欠账。
- **还欠**：`map.html`（40192）全套十六页改造（h1、§03 清单、§06 标题、轮次表 118–131、两张图注）；主页 README 徽章 `Map-15 pages` 和「现 195 张」「到 Round 123」两条计数；索引第 77 行前半句、表体 122–131；`now.html` 十链 nav 仍缺 One More。
- **blocked**：主台账 41KB；归档只到 R23；`writing.html`（需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `c2bc3d67` | sitemap 补收 R128–R131 八张配图，16 url / 63 img |
