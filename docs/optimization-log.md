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

**做了什么**

- **第一篇独立文章页上线**：`essay-harness.html`（《意识是 Agent，脑结构是 Harness》）
  - 命题 + 一句话 + 方法论手感：8 行映射表（工作记忆↔上下文、海马↔检索与轨迹、感觉运动↔工具调用、前额叶↔权限门控、基底节↔固定工具链、神经调质↔温度预算、可塑性↔微调、内感受↔空缺）
  - 三处类比塌陷（脑里没有“核”、脑没有可读配置、缺身体与情绪回路、尺度差）、三层版本（权重/结构/自我模型）、对 harness 设计的三条推论、三个可验证实验
  - 元信息齐全：`og:image`、`twitter:summary_large_image`、`theme-color`、canonical、`BlogPosting` JSON-LD；首屏长图 + 回链 issue #1
- `sitemap.xml` 登记新页（priority 0.8）
- `gallery.html` 追上进度：26 → **33 张**，新增 Round 6–8 分组（局域网、螺旋、点云、长卷、星图、赛道、闸门），导航补 `Essay 001`
- issue #1 已发布，作为这篇文章的“原文与后续修订位”

**为什么**

- 此前站点只有“仓库封面”与“实践笔记”两类内容，没有任何一篇能拿去当“观点”的东西；一篇文章页是从“作品集”往“有主张的人”迈的一步
- 这篇文章不是摆拍：它直接接上了 `shihai-harness` 那个真实存在的仓，把“改 harness 比换模型便宜”变成可讨论的论点
- gallery 落后 5 张已经两轮了，再不追就变成长期谎言

**commit**：`6210e37f`（essay page + sitemap）、`3b95392c`（gallery 33）

---

## 图片底库（短链尾号）

共 **33** 张。已落地位置见 gallery.html 与各仓 README。

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。

---

## 待办池（从高到低）

1. `index.html` 的 Gallery 卡片仍写 “18 covers”，实际已 33 张；该文件 10.4KB 且无局部 patch 能力，重推风险高，需整页重写 + 脚本比对链接与数字后再提交
2. `data-science-competitions` README 第二张图（候选 `SredCHoAyA` 已入 gallery，不能重复用，需另生一张）
3. `shihai-harness` README 第二张图（同上，候选 `tBtrpKuUpb` 已入 gallery）
4. 文章系列第二篇：为什么“改 harness 比换模型便宜”在工程与认知上都成立（接 issue #1）
5. 新建 `essays.html` 文章索引页，与 writing.html 并列
6. 各仓 README 徽章风格不统一（有的有徽章有的没）
7. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**：无改 description/topics 接口，已连续 5 轮 blocked）
8. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- 大文件（如 writing.html / index.html）重写后必须用脚本比对条目标题与链接，防止手滑改字
