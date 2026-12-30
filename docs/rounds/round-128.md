# Round 128 · 首页先将新页接上

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/wvZSh6NTTX" alt="One thin glass plate lifted out of a row of plates and hovering above its empty slot, the lifted plate's edge lit mint" width="880"></p>

<p align="center"><i>从一排里抽出一片、举到半空——站里多一页就是这么一回事。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

### 一、首页先将新页接上

`AWEsome639.github.io/index.html` 15797 → 16815（commit `fcec28db`，blob `b037d5ac…`）：

- **导航添一项**：「One More」排在 Projects 之后，全站导航从 15 项变 16 项；新页面终于从首页可点。
- **Latest 块重写**：从「Now 刚开」换成「One More 专页刚开」，并写明「现在排在第十六位」「sitemap 已收录」。旧句里「分轮索引已补到第 83 行」这种会过时的数字删掉，只留指向 round-128 的链。
- **「十五页」改「十六页」四处**：本页 Map 卡的 `Fifteen pages` → `Sixteen pages`；页首 strip 图注「十五个页面」→「十六个页面」，并添上 One More；Colophon 下方 strip 图注「十五页」→「十六页」；Elsewhere 列表首位加 `One More · 全集专页`。
- **Featured 新卡**：One More 专页单独一卡（新图 + 一句它回答哪四个问题），跟在「One More · 一局」后面。
- **页尾新 strip**：右端新插一片的图，作为整页收尾。
- 页内 `img` 15 → 17。

### 二、兜底页跟着收平

`AWEsome639.github.io/404.html` 6956 → 7151（commit `270000d5`，blob `ecdbf37e…`）：

- 导航在 Projects 后添 One More；页面清单添一酉「One More · 专页」（四节写完那一句），清单从 15 行变 16 行。
- 两处「十五页」口径改十六：`<meta name="description">` 和 Map 那行的说明。
- 页内那个字（「与」）从 4 降到 2，只动了旧句里两处，其余未碰。

## 为什么

上一轮只将 `onemore.html` 收进了 `sitemap.xml`，站内还没有任何一页链它——搜索引擎能爬，人不一定能。这轮先修两个最重要的入口页：首页（导航、Featured、Elsewhere 三处）和 404 兜底页（导航 + 页面清单）。两页口径一起改，免得一处说十五一处说十六。

## 复核

- 首页：回拉 16815 字节，`git hash-object` 得 `b037d5ac…`，和回执 `content.sha` 逐位相同；和旧版逐行 `diff` 只有六处预期变化，无漂字。计数 `Fifteen` 0、`Sixteen` 1、`十六` 4、`onemore` 5、`img` 17。
- 404：回拉 7151 字节，blob `ecdbf37e…` 和回执相同；`diff` 只有四处：description 一行、导航一行、清单一行、Map 说明一行，加两处旧句用字。`<li>` 16。
- 两页线上都无尾换行（服务端吞掉），和本地一致。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `wvZSh6NTTX` | 一道极细电蓝基线上排着十来片半透明玻璃薄竖片，其中一片被向上抽出悬在上方、原位留出空槽，抽出那片极薄，片顶和内壁透薄荷绿柔光，左上淡斜光 | 本页页首；首页 Featured 新卡封面 |
| `GX0Dl1grWI` | 一道极细电蓝长轨上密排玻璃薄竖片向右逐片微升，最右端刚补进一片更高更薄的新片、片顶片缘透薄荷绿，右上淡蓝体积光 | 首页页尾 strip |

两张已备到本地 `covers/`，现 206 个。`wvZSh6NTTX` 在本页和首页各用一次，按「同图不用两处」的例外（记录页和落地页本就算两处）记一笔。

<p align="center"><img src="https://aka.doubaocdn.com/s/GX0Dl1grWI" alt="A hairline electric-blue rail holding a long row of thin translucent glass plates rising gently to the right, the newest plate at the far right taller, thinner and edge-lit mint, a soft blue beam from the upper right" width="880"></p>

## 待办池快照

- **已还**：首页导航缺 onemore；首页两处「十五页」；404 导航和页面清单；404 两处「十五页」；首页 Latest 停在第 83 轮。
- **还欠**：`map.html`（40192）的 h1「十五页」和轮次表 118–125 八行、主页 README 徽章 `Map-15 pages`——这两处要和前两页同口径改成十六；索引表体第 77 行半句。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（脚本生成，需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `fcec28db` | 首页接上 onemore，四处「十五页」改十六，新增专页卡和页尾 strip |
| `da4df205` | 本页首版（新句里六处那个字、两处「把」，同轮订正） |
| `b115f4af` | 本页用字订正 |
| `0925f346` | 本页补登 404 和上面几个 commit |
| `270000d5` | 404 页添 onemore、十六页口径 |
