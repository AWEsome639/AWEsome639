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

- **Essay 003 上线**：`essay-gates.html`（《355 款游戏的验收闸门》）：三层闸门表、必须可复算、误报比漏报代价高（带 one-more issue #4 的真事）、“数字要有出处”、闸门做不到的三件事
- `essays.html` 重写为三篇并列 + Queue 五条；`sitemap.xml` 加 `essay-gates.html`（8 条）
- **commit**：`eb2e37bb`、`42beebc5`

## Round 14 · 2026-12-28

- `essay-gates.html` 修两处洿留：`</h3>` → `</h2>`、`**闸门**` → `<b>闸门</b>`（线上复核残留格式标记 0）
- `gallery.html` 新增 Round 13–14 分组 3 张，图库 41 → **44 张**
- `projects.html` 重写：头部加“叠层抽展”宽图、导航补 `Essays` 与 `Gallery`、站点仓描术更新
- **commit**：`e97de5db`、`f3b16528`、`fb9e3c56`（台账 `dc47aebd`）
- **本轮生图 2 张**：`UqCacxRvqP`、`DducTCU4Yb`

## Round 15 · 2026-12-28

**策略调整**：用户这一轮明确说“图片适量就行”“图也别疯狂放”。从前十二轮攒的 46 张图已足够支撑现在所有页面，
后续改为**图片按需、文本与结构优先**（每轮默认 0–1 张，除非新页面确实需要）。

**做了什么**

- `index.html` 重写：
  - 新增顶部“Latest”条（Essay 003），首页不再只有静态卡片
  - Essay 卡从“Two essays”改成三篇并列（001 / 002 / 003），Queue 仍为 5
  - Gallery 卡那句写死的“33 covers”拆掉 —— 改成不写数字的说法，并补一句“图库自己数图”，从此再也不会陈旧
- `README.md`:
  - 新增 **🧠 Essay 系列** 一节（三篇表格 + 待写队列 + gallery 入口）
  - 顶部徽章行加 `Essays · 3 published`、`Gallery · visual archive`；
  - 仓库地图里站点仓描述补上“写作索引 / 文章系列 / 图库”

**为什么**

- 首页那句“33 covers”是全站唯一一处会自己变错的硬编码数字，早就应当改成不依赖人的写法
- README 是 GitHub 上看到的第一屏，之前没有 Essay 系列入口，新读者看不到那个“人脑 ↔ Harness”的起点

**commit**：`7c92069a`（index）、`fce1ae23`（README）

**本轮生图 0 张**（按用户“图片适量”要求，本轮不动图库，只修结构与文字）

---

## 图片底库（短链尾号，共 46 张）

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb` `9HJOe734Z8` `ypcIrUoDYu` `ZlHqk2R0nA` `wDy05oN9De` `v0HWjkDTVc` `G9RlvyIN62` `VqGllf98Cu` `95NNdAsUNQ` `OSimqCTQWe` `j3t1MtGkxM` `UqCacxRvqP` `DducTCU4Yb`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。
> 同张图不在两处重复使用（图库是存档页，收录已经用过的图，属于例外且只存在这一处）。

---

## 待办池（从高到低）

1. `writing.html` 页头加一行指向 `essays.html`（大文件 24883 bytes，重推需脚本比对 66 条笔记）
2. Essay 004：84 场竞赛的收益曲线（待写，展厅已有数据）
3. `tianchi-sql-camp-notes` 第二张图（README 8301 bytes，需整篇重推）
4. 各仓 README 徽章风格不统一（可统一成 shields.io flat-square 同一套色）
5. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**，已连续 12 轮 blocked）
6. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- **图片适量**：图库已有 46 张，够用；默认不再每轮生图，新页面真的需要才生
- 大文件（如 writing.html / index.html）重写后必须用脚本比对链接与数字，防止手滑改字
- 能在页面里算出来的数字（如图数）就用计算值或不写数字，不写死
- 写完就复核：`</h3>`、`**` 这类残留格式标记也要检查，不只是看字数对不对
