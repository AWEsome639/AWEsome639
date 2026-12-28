# GitHub 优化台账

每一轮都真实动一下，做完记一笔：改了什么、为什么、commit、消耗了多少图。

## Round 1 · 2026-12-28

**做了什么**

- 新增 `assets/header-dark.svg` / `assets/header-light.svg`：1280×300 主题自适应头图（深/浅两套，`<picture>` + `prefers-color-scheme` 自动切换）
- README 重排：头图 → 社交/统计徽章行 → 一句话定位 → **仓库地图**（8 个仓库一眼可扇）→ 原有全部内容
- 事实零改动：355 / 84 / 18 / 121 / 66 等数字与全部外链保持原文，只动结构与视觉

**commit**：`c925dd5a`（头图）、`16f05811`（README）、`58d7123b`（台账）

---

## Round 2 · 2026-12-28

**做了什么**

- **生图 12 张**（统一视觉语言：深炭蓝 #0d0f12 底 / 电蓝 #3d6bff + 薄荷绿 #12d6c4、细几何线稿、大留白、图内零文字）
- README 嵌入 3 张封面：One More（磁贴网格）、CAD2BIM（平面图纸展开成立体线框）、数据竞赛（曲线 + 排名阶梯）
- 站点 `AWEsome639.github.io` 上新 3 张：首屏 hero（玻璃面板 + 坐标系）、4 个 Featured 卡片封面、成就环数字条、写作卡封面
- `index.html` 同步把 `og:image` / `twitter:image` 换成分享卡（外链分享时终于有图了）
- 站点导航与 JSON-LD（Round 1.5）已生效，`projects.html` 13 仓索引页 200

**为什么**

- 纯文字页面缺少视觉锚点；用户明确要求把额度用在生图上，并同意“页面大小无所谓”
- 分享卡之前指向 one-more 截图，跟站点主题不搭

**commit**：`cf000488`（README 封面）、`dfdc7747`（站点首页视觉）、`aad8e183`（projects/sitemap/robots）

**图片映射**

| 位置 | 短链尾号 | 内容 |
|---|---|---|
| README / 站点 One More | `zyWWJFkLji` | 圆角磁贴网格，一格发光 |
| README / 站点 CAD2BIM | `JuZ9UkJ5Hr` | 平面图纸渐变立体线框 |
| README / 站点竞赛 | `z8X42HNy7g` | 交错曲线 + 细分排名阶梯 |
| 站点 hero | `wUiolFZis6` | 同心圆坐标 + 斜切玻璃面板 |
| 分享卡 OG | `C1esD1A2tU` | 左侧留白 + 右侧漂浮磁贴 |
| 站点写作卡 | `LZt0WXjYko` | 扇面展开半透明纸页 |
| 站点数字条 | `xYYdE8pdOI` | 环形徽记 + 刻度环 |
| 站点 NFL 卡 | `ZjuOrI2wKL` | 抽象球场网格 + 轨迹弧 |
| 未落地（待用） | `JT3U2Ed3Bg` | 发光二叉树 + 代码括号 |
| 未落地（待用） | `duTqhcYADo` | 环形节点网络（agent） |
| 未落地（待用） | `XmdnY1gD9s` | 粒子长河横幅 |
| 未落地（待用） | `PWK3Y1HMBZ` | 等轴测发光方块阵列 |

> 短链为 30 天签名票据，到期需替换；本地备份在同名 PNG。

---

## 待办池（从高到低）

1. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**：当前 MCP 无改 description/topics 的接口）
2. `oj-solutions` 缺题号目录索引，点进去只能翻文件树
3. `one-more` 首屏三张截图未压缩（PNG 原图），移动网络加载慢
4. 剩余 4 张已生成图未落地：`JT3U2Ed3Bg` / `duTqhcYADo` / `XmdnY1gD9s` / `PWK3Y1HMBZ`（可用于 oj-solutions、shihai-harness、主页横幅、数据竞赛页）
5. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档
6. 写作 66 篇只有索引页一个入口，缺按主题分类的二级页
7. 各仓 README 徽章风格不统一（有的 flat，有的无徽章）
8. 站点 `writing.html` 还没图（未读全文，需先读再改）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动 `one-more` 业务代码
- 不引入不稳定的第三方图像服务（统计卡、访客数一律不上），徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链
- 每轮至少 1 个 commit，鼓励一轮多件；用户已授权不必顾虑提交噪音与页面重量
