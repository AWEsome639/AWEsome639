# Round 126 · 新建 onemore.html —— 三百多局的那个项目终于有专页

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/Lx9hoTVqLu" alt="Three thin translucent glass plates standing on one hairline electric-blue line, each taller and thinner than the one before, the third edge-lit mint, one faint diagonal beam from the upper left" width="880"></p>

<p align="center"><i>三片立在同一条线上，一片比一片高、一片比一片薄——三百多局就是这般攒起来的。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

新建 `AWEsome639/AWEsome639.github.io/onemore.html` 0 → 10264（commit `56c532c8`，blob `ec432868…`）：

- 全站第十六页，也是第一个「单个项目」专页。四节：它是什么 / 数字怎么算的 / 下一页要去的地方 / 怎么读这个仓。
- 数字全部按已发布口径写：355 款、420 个 `.ets`、12 种语言、v2.0.1；v2.1.0 目标 394 款 / 18 种语言 / 143 项成就。没有新数字，只把它们集中到一页。
- 四个入口：仓库首页、`one-more` issue #3、issue #4（对应 Essay 003）、`onemore-privacy/`。
- 头信息齐：description、og 五项、twitter 五项、`SoftwareApplication` JSON-LD（含 `codeRepository` 与 `softwareVersion`）、canonical、theme-color。
- 两张本轮新图：首屏 `xt2itg2m8G`、02 节后 `g9jeXS651b`，均不与其他页重复。

## 为什么

主页与 Projects 里都挂着 One More，但一直没有一页能单独回答「它到底是什么、数字怎么算的、下一个版本差多少」。轮次表里它出现得最多，却只有一句话位置——这一轮把这个空洞补上。

## 复核

- 回拉按 commit sha `56c532c8`：10264 字节，与回执 size 一致。
- 数字校对：`355` 出现 2 次、`420` 1 次、`394` 1 次、`v2.0.1` 4 次；全文「把」0。
- 新页 nav 十一项，与 `map.html` / `repos.html` 的导航口径一致。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `xt2itg2m8G` | 一道极细电蓝基线上密排半透明玻璃薄竖片逐片升高，最右六片更高更薄、片顶片绽透薄荷绿，左上淡斜光 | `onemore.html` 首屏 |
| `g9jeXS651b` | 一道极细电蓝横梁下挂一排极薄玻璃短签，越右越长越薄，最右三四枚尖端透薄荷绿，右上淡蓝体积光 | `onemore.html` 02 节后 |
| `Lx9hoTVqLu` | 一道极细电蓝长线上立三枚极薄玻璃方片，逐片抬高变薄，第三片最高片缘透薄荷绿，左上淡斜光 | 本页页首 |

三张已备到本地 `covers/`，现 202 个。

## 待办池快照

- **已还**：One More 缺专页；轮次表欠账未动（本轮未碰 `map.html`，继续排在下一轮）。
- **还欠**：`onemore.html` 尚未接进 `index.html` / `map.html` / `repos.html` 的页面清单与 `sitemap.xml`（下一轮补）；索引表体第 77 行半句；`map.html` 轮次表 118–125 八行；`sitemap.xml` 未收 122–126 新图。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（脚本生成，需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `56c532c8` | 新建 `onemore.html`，One More 合集专页，两张新图落地 |
