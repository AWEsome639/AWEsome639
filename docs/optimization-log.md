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

**做了什么**

- **再生 3 张**：纸页堆叠（写作）、三级台阶（竞赛排名）、竖版棋盘 9:16（手机端）
- `one-more` README 首屏加竖版棋盘头图（原来只有截图，没有任何单人英雄图）
- `data-science-competitions` README 加排名台阶封面
- `index.html` 导航加 Gallery，并新增一个 Gallery 卡片（纸页堆叠图）；`projects.html` 导航同步加 Gallery
- `gallery.html` 新增 Round 4 分组，累计 21 张

**为什么**

- 三个流量最大的页面（profile、one-more、dsc）之前只有两个有图；one-more 是账号里最重的项目，反而没有任何视觉入口
- gallery 建好后没有导航入口，只能从 sitemap 或直接改 URL 进入，相当于藏起来了

**commit**：`26fff00e`（one-more）、`3673ad6d`（dsc）、`9e21743b`（站点导航 + 首页 gallery 卡）、`c1bc1b2a`（gallery 分组）、`748015c5`（台账）

## Round 5 · 2026-12-28

**做了什么**

- **再生 5 张**：表格光带（天池 SQL）、水下光波（underwater）、球场方格（NFL）、玻璃图表（figures）、建筑图层剖面（cad2bim-work）
- 把四个一直“裸奔”的小仓 README 全部加上首屏封面：`nfl-bdb-2027-university-track`、`underwater-writeup`、`tianchi-sql-camp-notes`、`shihai-nfl-figs`
- `cad2bim-work` README 加剖面图（该仓是唯一有完整方法描述、却一张图都没有的技术仓）
- `gallery.html` 新增 Round 5 分组，累计 26 张；副标题由“20 张”改为准确的 26 张

**为什么**

- 四个小仓是“写了但没人看”的典型：内容完整、安装步骤清楚，但从仓首页进入没有任何视觉锚点，一不小心就被当成草稿
- 之前每轮只往“大仓”加图，小仓一直是 0 图，仓库网格看起来厚度不均；这轮先把它们拉到同一水平线

**commit**：`284ae0e4`（nfl-bdb）、`ebbffe41`（underwater）、`8a137c63`（tianchi）、`9ca0bd3a`（shihai-nfl-figs）、`c937af57`（cad2bim-work）、`9ed26d78`（gallery 分组 + 26 张计数）

## Round 6 · 2026-12-28

**做了什么**

- **再生 3 张**：双机对弈（局域网，两块相对面板）、螺旋网格（刷题的长跑曲线）、点云剖面（八类语义点云分层）
- `one-more` README 在截图带下面加一条局域网对战宽图，正好压在“局域网对战 22 款”这个卖点上
- `oj-solutions` README 加第二张图（螺旋线爬到终点），对应“三站 3070 题”那条主线
- `cad2bim-task002` README 加首图——它是 cad2bim 三仓里唯一连一张图都没有的

**为什么**

- one-more 的卖点里“局域网对战”在 README 上一行字带过，没有任何视觉；而它恰好是“完全离线”之外最不好解释的能力
- task002 与 task001 内容同源、命名相似，人一眼分不清；给 task002 一张“点云分层”的封面，比加一段解释有效

**commit**：`0f436f67`（oj-solutions 第二图）、`0ce5555e`（cad2bim-task002 首图）、`cacb995b`（one-more 局域网图）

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

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。

---

## 待办池（从高到低）

1. `writing.html`（22KB）通篇无图，首屏需要 hero（纸页堆叠已生成但未落地）——连续 4 轮延后，下轮优先单独做
2. `index.html` 的 Gallery 卡片还写着 “18 covers”，实际已是 26 张（再等齐 29 张一次改完）
3. `gallery.html` 需追上 Round 6 的 3 张新图（累计 29 张）
4. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**：无改 description/topics 接口，已连续 4 轮 blocked）
5. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档
6. `data-science-competitions` README 可加第二张图（目前仅一张封面）
7. 各仓 README 徽章风格不统一

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
