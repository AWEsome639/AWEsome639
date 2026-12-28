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

**做了什么**

- **再生 2 张**：写字长卷（2428×971）、索引星图（2428×971）
- **把 `writing.html` 整页重写**（22531 → 24883 bytes）：首屏加 hero 长卷图、尾部加星图收尾带、导航补 `Projects`与 `Gallery`、`og:image` + `twitter:summary_large_image` + `theme-color`、新增 `CollectionPage` JSON-LD（作者与 8 个系列的条目数）
- 66 条笔记逐条原样保留（已用脚本比对 `<li>` 文本，66/66 对得上，2 处修正见下）
- 修正：初稿把笔记 #5 的「五个候选只活一个」误写成「四个候选」，第二个 commit 立即改回

**为什么**

- `writing.html` 是全站唯一一张图都没有的页面，也是待办池排第一的东西；22000 字的正文配一片纯色背景，读感很差
- 它有 8 个系列、66 条笔记，是“内容最多、视觉最弱”的一页——纯 CSS 信息密度先生，加一张开阔的 long-form hero 把阅读节奏切开
- 另外三个页（index / projects / gallery）的导航都已包含 Gallery，只有写作页没有，是站内链闭环里缺的一环

**commit**：`faf1272f`（writing 首图 + 元信息 + 导航 + JSON-LD）、`f03bdef8`（修正 #5 措辞）

---

## 图片底库（短链尾号）

| 尾号 | 内容 | 已落地 |
|---|---|---|
| `zyWWJFkLji` | 磁贴网格 | README / 站点 / gallery |
| `JT3U2Ed3Bg` | 发光二叉树 | oj-solutions / gallery |
| `4rO2XyjXKV` | 工具环 | shihai-harness / gallery |
| `JuZ9UkJ5Hr` | 图纸立体 | README / 站点 / gallery |
| `ZjuOrI2wKL` | 球场轨迹 | 站点 NFL 卡 / gallery |
| `z8X42HNy7g` | 曲线与阶梯 | README / 站点 / gallery |
| `wUiolFZis6` | 坐标系玻璃 | 站点 hero / gallery |
| `C1esD1A2tU` | 分享卡 | og:image / gallery |
| `LZt0WXjYko` | 扇开纸页 | 站点写作卡 / gallery |
| `xYYdE8pdOI` | 成就环 | 站点数字条 / gallery |
| `n0mDD2uclM` | 画框墙 | gallery / gallery og |
| `m0pDgGEAIY` | 晶格路径 | gallery |
| `Bifnt82Lpm` | 数据面板 | gallery |
| `N8V2ox3JPF` | 天际线 | gallery |
| `XmdnY1gD9s` | 粒子长河 | gallery |
| `PWK3Y1HMBZ` | 等轴测方块 | gallery |
| `duTqhcYADo` | 节点网络 | gallery |
| `G1xUUb2byt` | 竖版磁贴 | gallery |
| `a9kAVzuZ0M` | 纸页堆叠 | 首页 gallery 卡 / gallery |
| `mwTO903sML` | 排名台阶 | dsc README / gallery |
| `wTuX2XeD63` | 竖版棋盘 | one-more README / gallery |
| `bOjJHRM4od` | 表格光带 | tianchi-sql-camp-notes / gallery |
| `kMVnUauTYR` | 水下光波 | underwater-writeup / gallery |
| `3cudxCqHi9` | 球场方格 | nfl-bdb-2027-university-track / gallery |
| `bqPZnV0tvH` | 玻璃图表 | shihai-nfl-figs / gallery |
| `2IbPEfJKUu` | 图层剖面 | cad2bim-work / gallery |
| `MavLqkuol7` | 双机对弈 | one-more README / 待入 gallery |
| `SrzoVPv8Oz` | 螺旋网格 | oj-solutions README / 待入 gallery |
| `p6CyM8mGBB` | 点云剖面 | cad2bim-task002 README / 待入 gallery |
| `CK7S3KonNp` | 写字长卷 | writing.html hero + og:image |
| `t5TIJfuCx7` | 索引星图 | writing.html 尾部 / 待入 gallery |

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。

---

## 待办池（从高到低）

1. `index.html` 的 Gallery 卡片还写着 “18 covers”，实际库里已 31 张（下轮一次改完并加数字）
2. `gallery.html` 需追上 Round 6–7 的 5 张新图（26 → 31 张）
3. `data-science-competitions` README 可加第二张图（目前仅一张封面）
4. `shihai-harness` 可补第二张图（目前仅一张封面）
5. 各仓 README 徽章风格不统一（有的有徽章有的没）
6. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**：无改 description/topics 接口，已连续 4 轮 blocked）
7. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- 大文件（如 writing.html）重写后必须用脚本比对条目标题，防止手滑改字
