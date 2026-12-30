# Round 131 · onemore 专页补第五节

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/Hy31xXrP7H" alt="A hairline electric-blue baseline carrying a row of thin translucent glass plates rising to the right, an empty slot left just past the last plate" width="880"></p>

<p align="center"><i>排到最右还差一片，那道槽已经先亮了——三百九十四就画在那个位置上。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

`AWEsome639.github.io/onemore.html` 10264 → 12154（commit `3c6bf509`，blob `b21b4e8a…`）：

- **新增第五节「这一页在站里怎么被找到」**：一张四行进路表（首页 Featured 卡 / 404 清单 / Repos 表下那段 / sitemap），把前几轮刚接上的四个入口反过来在专页里记一遍。理路还能顺着往回走，而不是只在别页往这里指。
- **末句留一截还欠着的**：`map.html` 仍是十五页口径，还没把这一页写进清单和轮次表。这句不是承诺，是摊开来的欠账。
- **§03 后插一张图**：`Hy31xXrP7H`，图注落在「三百九十四就是最右那道空槽」——表里三行数字，一张图收住。
- **§05 后插一张图**：`xnHdwZEbaw`，四条细线汇到同一片玻璃，图注落在「第五条还在画」。
- **nav 补一项**：`onemore-privacy/` 的 Privacy，排在 Colophon 之后。§04 表里第四行就是这个隐私页，nav 里一直点不到，这轮补齐；nav 11 → 12。
- **head 的 description** 补了「以及它在站里怎么被找到」?—— 没有加问号，是把它归进了这页的自述。
- `img` 2 → 4。

## 为什么

上一轮把 `map.html` 往下一轮让开了，这一轮本来只剩它。但它 40192 字节、表体 128 行，还要再插十二行——输出量和残页风险都比这一页大得多。而 `onemore.html` 还有个更紧口子：站里四处往它指，它自己只在 nav 里指回去，没有一节说清「我从哪被人看见」。补这一节成本低、收得住，且能把地图那张欠账写进正文。

## 复核

- 回执 size 12154、blob `b21b4e8a…`；按 commit sha 回拉，`git hash-object` 逐位相同。
- 与旧版 `diff`：四段，全在预期内——head 一行、nav 一行、§03 后一个 figure、§04 后一节加一个 figure。没漂字、没丢句、没改旧句子。
- 新句里的用字：无新增「与」「把」；旧句只留 footer 那一处「数字与版本号以仓库为准」，未动。
- 事实未动：355 / 420 / 12 / v2.0.1 / 394·18·143 / 还差三十九款，全部照旧。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `Hy31xXrP7H` | 一道极细电蓝基线上玻璃薄竖片向右渐高，最右片之后留一道空槽，槽底泛淡薄荷绿 | 本页页首；`onemore.html` §03 之后 |
| `xnHdwZEbaw` | 四条极细电蓝线从左侧不同高度汇向一片竖立玻璃薄板，接触处各一枚极小光点，片顶片缘透薄荷绿 | 本页中段；`onemore.html` §05 之后 |

两张已备到本地 `covers/`，现 212 个。

<p align="center"><img src="https://aka.doubaocdn.com/s/xnHdwZEbaw" alt="Four hairline electric-blue lines converging onto one upright translucent glass plate edged in mint" width="880"></p>

## 待办池快照

- **已还**：专页缺「被谁找到」这一节；nav 里点不到隐私页。
- **还欠**：`map.html`（40192）的全套十六页改造（h1、§03 清单、§06 标题、轮次表 118–129 十二行、两张图注）；主页 README 徽章 `Map-15 pages` 与「现 195 张」「到 Round 123」两条计数；索引第 77 行前半句与表体 122–130；`sitemap.xml` 现差八张图（R128/R129/R130 六张、本轮两张）。
- **blocked**：主台账 41KB；归档只到 R23；`writing.html`（需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `3c6bf509` | onemore 专页：新增第五节、两张新图、nav 补 Privacy |
