# GitHub 优化台账

每一轮都真实动一下，做完记一笔：改了什么、为什么、commit、消耗了多少图。

## Round 1 · 2026-12-28

- `assets/header-dark.svg` + `assets/header-light.svg`（1280×300 主题自适应头图）
- README 重排：头图 → 徽章 → 定位 → 仓库地图 → 原有内容，事实零改动
- **commit**：`c925dd5a`、`16f05811`、`58d7123b`

## Round 2 · 2026-12-28

- 生图 12 张，统一视觉（深炭蓝 #0d0f12 / 电蓝 #3d6bff + 薄荷绿 #12d6c4）
- README 3 张封面；站点 hero + 4 张卡片封面 + 成就环 + 写作封面；og / twitter 图换分享卡
- `projects.html`（13 仓索引）、`sitemap.xml`、`robots.txt`
- **commit**：`aad8e183`、`cf000488`、`dfdc7747`

## Round 3 · 2026-12-28

- 再生 6 张；`oj-solutions` 加二叉树封面，`shihai-harness` 加工具环封面
- 新建 `gallery.html`（18 张图一页）；sitemap 登记 gallery
- **commit**：`597ddcec`、`adfd9ff8`、`f4c1c197`、`3f9d9549`、`b684bc1b`

## Round 4 · 2026-12-28

- 再生 3 张；`one-more` 竖版棋盘头图、`data-science-competitions` 排名台阶封面
- `index.html` 导航加 Gallery + Gallery 卡片；`projects.html` 同步；gallery 21 张
- **commit**：`26fff00e`、`3673ad6d`、`9e21743b`、`c1bc1b2a`、`748015c5`

## Round 5 · 2026-12-28

- 再生 5 张；四个无图小仓全部加首屏封面；gallery 26 张
- **commit**：`284ae0e4`、`ebbffe41`、`8a137c63`、`9ca0bd3a`、`c937af57`、`9ed26d78`

## Round 6 · 2026-12-28

- 再生 3 张；`one-more` 局域网宽图、`oj-solutions` 第二图、`cad2bim-task002` 首图
- **commit**：`0f436f67`、`0ce5555e`、`cacb995b`、`0cd3418b`

## Round 7 · 2026-12-28

- 再生 2 张；`writing.html` 整页重写（22531 → 24883 bytes）；66 条笔记脚本比对 66/66
- **commit**：`faf1272f`、`f03bdef8`、`db13482c`

## Round 8 · 2026-12-28

- 第一篇独立文章页 `essay-harness.html`；gallery 26 → 33；sitemap 登记
- **commit**：`6210e37f`、`3b95392c`、`5f4f1720`

## Round 9 · 2026-12-28

- 新建 `essays.html`（Published + Queue 六条）；`index.html` 重写，导航加 Essay、新增 Essay 卡、“18 covers”→“33 covers”
- **commit**：`32639d05`、`adba6e17`、`042cc8f1`

## Round 10 · 2026-12-28

- **Essay 002**（`essay-harness-cost.html`）；`essays.html` 两篇；sitemap 7 条；`data-science-competitions` 第二封面
- **commit**：`d305d6cc`、`7a90fc17`、`eafeda2e`

## Round 11 · 2026-12-28

- `shihai-harness` 第二封面（校验环）；`onemore-privacy` 首封面（空盒边界）
- `index.html` 重写（11080 → 11199）：Essay 区块两篇并列 + “5 more queued”，导航 `Essay`→`Essays`
- **commit**：`1cde8a6b`、`cf6f19b5`、`d7f9db95`

## Round 12 · 2026-12-28

**做了什么**

- `gallery.html` 33 → **41 张**：补上 Round 9–12 缺的 7 张（Essay 001 首屏、首页 Essay 卡、索引横幅、Essay 002 首屏、竞赛第二封面、校验环、空盒边界）+ 本轮新图（刻度插座）
- **修掉一类长期毛病**：副标题的图数改为 `document.querySelectorAll('figure img').length` 实时计算，
  以后加图再也不会出现“页上说 33、实际 41”的偏差
- 导航补 `Essays`
- `underwater-writeup` README 加 **第二张封面**（多层波面）

**为什么**

- gallery 落后是待办池第一条；上一轮已经追过 5 张，这次直接把 7 张补齐，并顺手把“写死的数字”换成计算值
- 第一次 push 后自查发现写成 8 张新图、总数应为 41 而副标题仍写 40，于是立即改成运行时计数（比再手改一个数字更根本）
- `underwater-writeup` 这篇写的是“bias 而不是 variance”，而旧头图只讲了“水下”，没有讲“一层层偏差在哪”；
  多层错位的水面正好对应“偏差就在某一层里”

**commit**：`9d3eee47`（gallery 补全）、`b3086c0a`（图数改为计算值）、`50dfdd12`（underwater 第二封面）

**复核**：线上 `gallery.html` 41 个 `<figure>`、42 处 CDN 引用（41 图 + 1 og），11856 bytes

**本轮生图 2 张**：`VqGllf98Cu`（刻度插座）、`95NNdAsUNQ`（多层波面）

---

## 图片底库（短链尾号，共 42 张）

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb` `9HJOe734Z8` `ypcIrUoDYu` `ZlHqk2R0nA` `wDy05oN9De` `v0HWjkDTVc` `G9RlvyIN62` `VqGllf98Cu` `95NNdAsUNQ`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。
> `95NNdAsUNQ` 只用于 underwater README，**未进 gallery**（同一张图不在两处重复使用）。

---

## 待办池（从高到低）

1. `projects.html` 导航补 `Essays`，与首页 / gallery 一致
2. `writing.html` 页头加一行指向 `essays.html`，把“工程笔记”与“文章”分开
3. Essay 003（355 款游戏的验收闸门）——接 `one-more` issue #3 / #4
4. `tianchi-sql-camp-notes` 第二张图（README 8301 bytes，需整篇重推）
5. 各仓 README 徽章风格不统一（有的有徽章有的没）
6. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**，已连续 9 轮 blocked）
7. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- 大文件（如 writing.html / index.html）重写后必须用脚本比对链接与数字，防止手滑改字
- 能在页面里算出来的数字（如图数）就用计算值，不写死
