# Round 129 · 仓库地图接上专页

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/V6vk4jd7yL" alt="Two panes of thin translucent glass standing on a hairline, the left one shorter, the right one taller and thinner with its top edge glowing mint" width="880"></p>

<p align="center"><i>索引矮一截、它指的那片高一头——这一轮就是将这句话写进 repos 页。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

`AWEsome639.github.io/repos.html` 13240 → 14883（commit `d8fd497f`，blob `350b2b88…`；同轮用字订正 `3fcb5f1d`，blob `41f23b98…`，size 仍 14883）：

- **导航多一项**：One More 排在 Projects 之后，11 项变 12 项。这是全站第四个将 onemore 写进导航的页（index、404 已在前两轮完成）。
- **01 表后添一段**：只说一件事——`one-more` 还有一页专页，355 局怎么数、420 个 `.ets` 怎么算、v2.1.0 往哪去都在那一页；本页只负责说「有这个仓」，专页负责说「仓里是什么」。表的 13 行事实一字未动。
- **02 节后新图一张**（`V6vk4jd7yL`）：两片玻璃立在同一道基线上，左矮右高、右片顶内壁透薄荷绿。图注落在「索引理应矮一截」。
- **04 节添一句**：最近补的不是新仓而是一条路，导航跟着加一项；索引的本分是新页一开就将路接上。
- **04 节末新图一张**（`hJ4qjv0WOb`）：一扇极薄玻璃片斜向扇开、扇根一枚薄荷绿光点。图注接「十几片不在一条线上，却都指着同一个点」。
- **页脚添一链**：One More，排在项目之后。
- `img` 4 → 6，`onemore` 出现 7 次（导航、表后一段、04 一节、页脚，加两处链接属性）。

## 为什么

前两轮只将 `onemore.html` 接进了首页和 404，仓库页还是老样子。repos 页是全站唯一一张「一仓一行」的表，one-more 排在首位却只能跳去 GitHub——读者想知道 355 这个数怎么来的，得自己找到专页。这轮只做一件事：补一条最短的路。

顺带一个好处：这张表本身仍写十三行、数字仍是 355/420/12/v2.0.1 和 84/18/前 3.7%，一字未动，和专页互为引用而不互相抄。

## 复核

- 首推回执 size 14883、blob `350b2b88…`；按 commit sha 回拉，`git hash-object` 逐位相同。
- 和旧版逐行 `diff`：只有六处新增（导航一行、表后一段、两处 figure 各五行含空行、04 一句、页脚一链），加一个尾换行差异，无漂字、无丢句。
- 新句里混进一处那个字，同轮以回执 blob 为 `sha` 整篇重推改正，回拉 `diff` 只那一行相差，计数 1 → 0。
- 旧句里原有的 5 处「与」未动（那是已发布的句子，不在本轮修正范围）。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `V6vk4jd7yL` | 一道极细电蓝基线上立着两片半透明玻璃薄板，左矮右高，右片更薄、片顶和内壁画透薄荷绿，左上一道极淡斜向体积光 | 本页页首；repos 页 02 节后 figure |
| `hJ4qjv0WOb` | 一扇极薄半透明玻璃片斜向错开排开，每片边缘一道极细电蓝线，扇根一枚极小薄荷绿光点，右上淡蓝体积光 | repos 页 04 节末 figure |

两张已备到本地 `covers/`，现 208 个。`V6vk4jd7yL` 在本页和 repos 页各用一次，按记录页和落地页并存的惯例记一笔。

<p align="center"><img src="https://aka.doubaocdn.com/s/hJ4qjv0WOb" alt="A fan of thin translucent glass panes splayed at an angle, each edge traced by a hairline blue line, a small mint point of light at the fan root" width="880"></p>

## 待办池快照

- **已还**：repos 页缺 onemore 链接（本轮）；index 和 404 的导航、十六页口径（R128）。
- **还欠**：`map.html`（40192）的 h1「十五页」、§03 页面清单、轮次表 118–128 十一行；主页 README 徽章 `Map-15 pages`；索引表体第 77 行半句；`now.html` 最近四轮仍停在 121–124。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（脚本生成，需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `d8fd497f` | repos 页导航、表后一段、04 一句、页脚接上 onemore，新增两张图 |
| `3fcb5f1d` | 同轮用字订正（那处改成「将」） |
