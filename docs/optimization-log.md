# GitHub 优化台账

每一轮都真实动一下，做完记一笔：改了什么、为什么、commit、消耗了多少图。

## Round 1 · 2026-12-28

- `assets/header-dark.svg` + `assets/header-light.svg`（1280×300 主题自适应头图）
- README 重排：头图 → 徽章 → 定位 → 仓库地图 → 原有内容，事实零改动
- **commit**：`c925dd5a`、`16f05811`、`58d7123b`

## Round 2 · 2026-12-28

- 生图 12 张；README 3 张封面；站点 hero + 4 张卡片封面 + 成就环 + 写作封面；og / twitter 换分享卡
- `projects.html`、`sitemap.xml`、`robots.txt`
- **commit**：`aad8e183`、`cf000488`、`dfdc7747`

## Round 3 · 2026-12-28

- 再生 6 张；`oj-solutions`、`shihai-harness` 首封面；新建 `gallery.html`（18 张）
- **commit**：`597ddcec`、`adfd9ff8`、`f4c1c197`、`3f9d9549`、`b684bc1b`

## Round 4 · 2026-12-28

- 再生 3 张；`one-more` 竖版棋盘头图、`data-science-competitions` 排名台阶封面；gallery 21 张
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

- 第一篇独立文章页 `essay-harness.html`；gallery 26 → 33
- **commit**：`6210e37f`、`3b95392c`、`5f4f1720`

## Round 9 · 2026-12-28

- 新建 `essays.html`（Published + Queue）；`index.html` 重写，导航加 Essay、Essay 卡、“18 covers”→“33 covers”
- **commit**：`32639d05`、`adba6e17`、`042cc8f1`

## Round 10 · 2026-12-28

- **Essay 002**（`essay-harness-cost.html`）；`essays.html` 两篇；`data-science-competitions` 第二封面
- **commit**：`d305d6cc`、`7a90fc17`、`eafeda2e`

## Round 11 · 2026-12-28

- `shihai-harness` 第二封面（校验环）；`onemore-privacy` 首封面（空盒边界）
- `index.html` 重写：Essay 区块两篇并列，导航 `Essay`→`Essays`
- **commit**：`1cde8a6b`、`cf6f19b5`、`d7f9db95`

## Round 12 · 2026-12-28

- `gallery.html` 33 → **41 张**，Round 9–12 分组；副标题图数改为运行时计算（`querySelectorAll('figure img')`）
- `underwater-writeup` 第二封面（多层波面）
- **commit**：`9d3eee47`、`b3086c0a`、`50dfdd12`

## Round 13 · 2026-12-28

**做了什么**

- **Essay 003 上线**：`essay-gates.html`（《355 款游戏的验收闸门》）
  - 三层闸门（硬门 / 软门 / 记账）对照表 + 一条硬规矩“必须可复算” + 误报比漏报更贵（带 one-more issue #4 的真事）
  - “数字要有出处”一节，直接把 Round 12 那条经验（图数用运行时计算）写进文章
  - 闸门做不到的三件事；全文带 hero + 中间一张刻度图（两张不同的图，不重复）
- `essays.html` 重写：Essay 003 置顶三篇并列，Queue 去掉已写的一条，换成“水下噪声：bias 而不是 variance”；
  JSON-LD `hasPart` 扩到三篇
- `sitemap.xml` 加 `essay-gates.html`（现 8 条）

**为什么**

- 这是待办池第 3 条，而且它是账号里最有说服力的一类内容：不是“我做了很多”，而是“我为什么能确定它们还是好的”
- 355 / 420 / 12 / v2.0.1 / v2.1.0 目标 394·18·143 这些数字全部原样引用，没改一个

**commit**：`eb2e37bb`（essay-gates）、`42beebc5`（essays + sitemap）

**复核**：线上 `essay-gates.html` 9615 bytes、`essays.html` 6982 bytes（含 2 处指向新文）

**已知待修**：`essay-gates.html` 第三节标题的闭标签误写成 `</h3>`（应为 `</h2>`），渲染不受影响，
下一轮连同页面其他改动一起重推时改掉（即便如此次不能变形，也记在这里）。

**本轮生图 2 张**：`OSimqCTQWe`（成排闸门）、`j3t1MtGkxM`（刻度与棋子）

---

## 图片底库（短链尾号，共 44 张）

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb` `9HJOe734Z8` `ypcIrUoDYu` `ZlHqk2R0nA` `wDy05oN9De` `v0HWjkDTVc` `G9RlvyIN62` `VqGllf98Cu` `95NNdAsUNQ` `OSimqCTQWe` `j3t1MtGkxM`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。
> 同一张图不在两处重复使用（例：`95NNdAsUNQ` 只在 underwater README）。

---

## 待办池（从高到低）

1. `essay-gates.html` 第三节 `</h3>` → `</h2>`（下一轮随其他改动一起修）
2. `projects.html` 导航补 `Essays`，与首页 / gallery / essays 一致
3. `writing.html` 页头加一行指向 `essays.html`
4. `gallery.html` 加 Round 13 两张（成排闸门、刻度与棋子）→ 应 43 张
5. Essay 004：84 场竞赛的收益曲线
6. `tianchi-sql-camp-notes` 第二张图（README 8301 bytes，需整篇重推）
7. 各仓 README 徽章风格不统一
8. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**，已连续 10 轮 blocked）
9. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- 大文件（如 writing.html / index.html）重写后必须用脚本比对链接与数字，防止手滑改字
- 能在页面里算出来的数字（如图数）就用计算值，不写死
