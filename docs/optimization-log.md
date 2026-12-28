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

- 再生 6 张（画框墙、晶格、工具环、数据面板、天际线、竖版磁贴）
- `oj-solutions` 加二叉树封面，`shihai-harness` 加工具环封面
- 新建 `gallery.html`（18 张图一页）；sitemap 登记 gallery
- **commit**：`597ddcec`、`adfd9ff8`、`f4c1c197`、`3f9d9549`、`b684bc1b`

## Round 4 · 2026-12-28

- **再生 3 张**：纸页堆叠（写作）、三级台阶（竞赛排名）、竖版棋盘 9:16
- `one-more` 首屏竖版棋盘头图；`data-science-competitions` 排名台阶封面
- `index.html` 导航加 Gallery + 首页 Gallery 卡片；`projects.html` 导航同步
- `gallery.html` 新增 Round 4 分组，累计 21 张
- **commit**：`26fff00e`、`3673ad6d`、`9e21743b`、`c1bc1b2a`、`748015c5`

## Round 5 · 2026-12-28

- **再生 5 张**：表格光带、水下光波、球场方格、玻璃图表、建筑图层剖面
- 四个一直无图的小仓全部加首屏封面：`nfl-bdb-2027-university-track`、`underwater-writeup`、`tianchi-sql-camp-notes`、`shihai-nfl-figs`；`cad2bim-work` 也补上
- `gallery.html` 新增 Round 5 分组，26 张
- **commit**：`284ae0e4`、`ebbffe41`、`8a137c63`、`9ca0bd3a`、`c937af57`、`9ed26d78`

## Round 6 · 2026-12-28

- **再生 3 张**：双机对弈（局域网）、螺旋网格（刷题）、点云剖面
- `one-more` 截图带下方加局域网对战宽图；`oj-solutions` 第二图；`cad2bim-task002` 首图
- **commit**：`0f436f67`、`0ce5555e`、`cacb995b`、`0cd3418b`

## Round 7 · 2026-12-28

- **再生 2 张**：写字长卷（2428×971）、索引星图（2428×971）
- `writing.html` 整页重写（22531 → 24883 bytes）：hero 长卷图、尾部星图、导航补 Projects/Gallery、`og:image` + `twitter:summary_large_image` + `theme-color`、`CollectionPage` JSON-LD
- 66 条笔记逐条保留（脚本比对 `<li>` 文本，66/66）；修正 #5 “五个候选”误写
- **commit**：`faf1272f`、`f03bdef8`、`db13482c`

## Round 8 · 2026-12-28

- **第一篇独立文章页上线**：`essay-harness.html`（《意识是 Agent，脑结构是 Harness》）
  - 8 行映射表、四处类比塌陷、三层版本（权重/结构/自我模型）、对 harness 设计的三条推论、三个可验证实验
  - `og:image` + `twitter:summary_large_image` + `theme-color` + canonical + `BlogPosting` JSON-LD，页尾回链 issue #1
- `sitemap.xml` 登记新页；`gallery.html` 26 → **33 张**（补 Round 6–8 分组，导航加 Essay 001）
- **commit**：`6210e37f`、`3b95392c`、`5f4f1720`

## Round 9 · 2026-12-28

**做了什么**

- **新建 `essays.html` 文章索引页**：上方一张“索引书架”横幅图；`Published` 区块放 Essay 001；
  下面是 **Queue**（6 条待写选题，每条一句为什么值得写、证据在哪里），导航接回四个主页面；带 `CollectionPage` JSON-LD
- **`index.html` 整页重写**（10446 → 11080 bytes）：
  - 导航新增 `Essay`
  - 新增 `Essay` 区块：折页裹光核卡片 + “Read essay 001 →” + “all essays”
  - Gallery 卡片文案 **“18 covers” → “33 covers”**（拖了三轮的数字终于对上）
- `sitemap.xml` 加 `essays.html`（现 6 条）
- 重写后用脚本比对：旧版 48 个链接 → 新版只多 3 个（essay 导航、essay 页、essays 页），**零删除**；数字 84 / 18 名次 / 3.7% / 121 / 17-17 / 355 / 394 / 420 / 66 全部一致

**为什么**

- 只有一篇文章时，目录页看着空；但目录页的价值不在“现在有几篇”，而是把**接下来要写什么**摊开——
  等于给这个账号定一条内容路线，而不是等灵感
- Queue 里那 6 条全部落在已有仓（shihai-harness、one-more、data-science-competitions、cad2bim、oj-solutions、onemore-privacy），
  不靠虚构；写一条就能挂链，可预期
- 首页那句“18 covers”已经与事实差 15 张，属于“可验证的谎”，优先修

**commit**：`32639d05`（essays.html）、`adba6e17`（index 重写 + sitemap）

**本轮生图 2 张**：`9HJOe734Z8`（折页光核，首页 Essay 卡）、`ypcIrUoDYu`（索引书架，essays.html 横幅）

---

## 图片底库（短链尾号，共 35 张）

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb` `9HJOe734Z8` `ypcIrUoDYu`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。

---

## 待办池（从高到低）

1. 写 Essay 002（“改 harness 比换模型便宜”），并同时挂进 `essays.html` Published 与首页 Essay 卡
2. `data-science-competitions` README 第二张图（需新图，不能复用已入页的 `SredCHoAyA`）
3. `shihai-harness` README 第二张图（需新图，不能复用 `tBtrpKuUpb`）
4. `projects.html` 导航补 `Essay` / `Essays`，与首页保持一致
5. `writing.html` 页头加一行指向 `essays.html`，把“工程笔记”与“文章”分开
6. 各仓 README 徽章风格不统一（有的有徽章有的没）
7. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**：无改 description/topics 接口，已连续 6 轮 blocked）
8. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- 大文件（如 writing.html / index.html）重写后必须用脚本比对链接与数字，防止手滑改字
