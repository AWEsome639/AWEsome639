# GitHub 优化台账

每一轮都真实动一下，做完记一笔：改了什么、为什么、commit、消耗了多少图。

## Round 1 · 2026-12-28

**做了什么**

- 新增 `assets/header-dark.svg` / `assets/header-light.svg`：1280×300 主题自适应头图（`<picture>` + `prefers-color-scheme`）
- README 重排：头图 → 徽章行 → 一句话定位 → **仓库地图**（8 个仓库一眼可扇）→ 原有全部内容
- 事实零改动：355 / 84 / 18 / 121 / 66 等数字与全部外链保持原文

**commit**：`c925dd5a`、`16f05811`、`58d7123b`

---

## Round 2 · 2026-12-28

**做了什么**

- **生图 12 张**（统一视觉：深炭蓝 #0d0f12、电蓝 #3d6bff + 薄荷绿 #12d6c4、细几何线稿、图内零文字）
- README 嵌入 3 张封面；站点新 3 张（hero、Featured 卡片、成就环）+ 写作卡封面
- `og:image` / `twitter:image` 改为分享卡
- `projects.html` 13 仓索引页、`sitemap.xml`、`robots.txt` 上线

**commit**：`aad8e183`、`cf000488`、`dfdc7747`

---

## Round 3 · 2026-12-28

**做了什么**

- **再生 6 张图**（画框墙、晶格路径、工具环、数据面板、竖版磁贴、线稿天际线）；累计 18 张
- `oj-solutions` README 加封面（发光二叉树）：该仓原来是一张白底纯表格
- `shihai-harness` README 加封面（工具环）：把“contract → selfcheck → 提交”讲的就是这圈东西
- 新建 `gallery.html`：18 张图全部编入一页，分 Repository covers / Site / Second set 三组，每张带中文脚注
- `sitemap.xml` 登记 gallery，现有 4 个 url

**为什么**

- 仓库 README 是最大的流量入口，但之前只有主页和站点有图
- 图散在各个 commit 里没人看得见，需要一个聚合页当作品集门面

**commit**：`597ddcec`（oj-solutions）、`adfd9ff8`（shihai-harness）、`f4c1c197`（gallery）、`3f9d9549`（sitemap）

---

## 图片底库（短链尾号）

| 尾号 | 内容 | 已落地位置 |
|---|---|---|
| `zyWWJFkLji` | 磁贴网格，一格亮 | README / 站点 / gallery |
| `JT3U2Ed3Bg` | 发光二叉树 | oj-solutions / gallery |
| `4rO2XyjXKV` | 工具环 | shihai-harness / gallery |
| `JuZ9UkJ5Hr` | 图纸立体 | README / 站点 / gallery |
| `ZjuOrI2wKL` | 球场轨迹 | 站点 NFL 卡 / gallery |
| `z8X42HNy7g` | 曲线与排名阶梯 | README / 站点 / gallery |
| `wUiolFZis6` | 坐标系玻璃面板 | 站点 hero / gallery |
| `C1esD1A2tU` | 分享卡 | og:image / gallery |
| `LZt0WXjYko` | 扇开纸页 | 站点写作卡 / gallery |
| `xYYdE8pdOI` | 成就环 | 站点数字条 / gallery |
| `n0mDD2uclM` | 画框墙 | gallery（og:image 备用）|
| `m0pDgGEAIY` | 晶格路径 | gallery |
| `Bifnt82Lpm` | 数据面板 | gallery |
| `N8V2ox3JPF` | 线稿天际线 | gallery |
| `XmdnY1gD9s` | 粒子长河 | gallery |
| `PWK3Y1HMBZ` | 等轴测方块 | gallery |
| `duTqhcYADo` | 节点网络 | gallery |
| `G1xUUb2byt` | 竖版磁贴（9:16）| gallery |

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。

---

## 待办池（从高到低）

1. `index.html` / `projects.html` / `writing.html` 的导航里还没加 gallery 入口（目前只能从 sitemap 发现）
2. `writing.html`（22KB）通篇无图，需先读全文再插 hero（线稿天际线或画框墙）
3. `one-more` README 可用竖版磁贴图做 Hero
4. `data-science-competitions` README 可加数据面板图
5. `tianchi-sql-camp-notes`、`nfl-bdb-2027-university-track` README 可用已生成的图
6. `oj-solutions` 缺题号目录索引，点进去只能翻文件树
7. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**：无改 description/topics 接口）
8. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档
9. 各仓 README 徽章风格不统一

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动 `one-more` 业务代码
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链
- 每轮至少 1 个 commit，鼓励一轮多件；无需顾虑提交噪音与页面重量
