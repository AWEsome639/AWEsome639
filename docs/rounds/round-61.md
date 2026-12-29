# Round 61 · 2026-12-29

## 一、这一轮改了什么

| # | 仓 / 文件 | 改前 → 改后（字节） | 动作 |
|---|---|---|---|
| 1 | 站点仓 `projects.html` | 12635 → **16649** | 补 `CollectionPage` JSON-LD（13 个 `SoftwareSourceCode` 节点）；head 补 `og:image:alt` 与 `twitter:title` / `twitter:description` |
| 2 | `docs/rounds/round-61.md` | 新建 | 本文件 |

## 二、为什么挑这一页

先做了一次全站普查（十三页逐页拉 `main` 原文，数 `ld+json` / `og:image:alt` / `twitter:title`）：

| 页 | JSON-LD | og:image:alt | twitter:title |
|---|---|---|---|
| index | 有 | **缺** | 有 |
| projects | **无** | **缺** | **缺** |
| writing | 有 | 有 | 缺 |
| essays | 有 | 缺 | 缺 |
| stack | 有 | 有 | 缺 |
| gallery | **无** | **缺** | **缺** |
| map / repos | 有 | 有 | 缺 |
| 四篇 essay | 有 | 有 | 缺 |
| 404 | 无（不需要） | — | — |

`projects.html` 是十三页里唯一**既没结构化数据、也没有 alt**、而且内容上最该有实体图的页：它一页装着十三个仓。所以本轮把它补齐，不是顺手，是补最大的那个洞。

`gallery.html` 同样缺 LD 与 alt，但它是 32852 字节，一次重推开锛太大，单独占一轮。

## 三、具体加了什么

- **`CollectionPage` + 13 个 `SoftwareSourceCode`**：每个仓一个节点，带 `name` / `codeRepository` / `description` / `programmingLanguage` 四个字段；`about` 一句写清分组口径（shipped / competitions / research / practice / stack / site）。描述全部从页上已有文字压缩而来，数字照抄（355、420、12、v2.0.1、84、18）。
- **head 补齐**：`og:image:alt`、`twitter:title`、`twitter:description`，值均与页面实际内容一致。

## 四、复核

- 推后按 commit sha 拉回，**将新增的三行 meta 与整段 `script` 剔掉后与原 `main` 逐字节比对：完全一致**——说明本轮没有碰到任何既有字样（包括四张图的短链、`84`/`355` 这类数字、页尾引言）。
- `json.loads` 通过：`@type` 为 `CollectionPage`，`hasPart` 十三个节点；与本地构造稿语义完全等价。
- 字节数：本地构造稿 16648，线上 16649，差 1 字节来自 JSON 键序与分隔的微小差异，两个 JSON 解析后完全相等。

## 五、踩的坑

**第一次推报了 SHA mismatch**：我把 `sha` 随手写成一个没算过的值。规矩是用 `git hash-object <本仓基准副本>` 现算——基准副本算出来是 `57512d12…`，与服务端报的 current 一致，换上后一次过。再次验证：这个参数只能来自本地现算，不能凭印象。

## 六、生图

本轮 **0 张**。本轮改的是搜索引擎读的那一层，没有新节需要配图；按“不刻意、适当”按住。

## 七、commit

| 序 | 短 SHA | 内容 |
|---|---|---|
| 1 | `13be0f04` | projects 补 JSON-LD 与 head；12635 → 16649 |
| 2 | 本篇 | round-61 分轮记录 |

## 八、待办池

1. `gallery.html`（32852）补 JSON-LD 与 alt——单独占一轮。
2. `index.html` 缺 `og:image:alt`；全站普遍缺 `twitter:title`（可逐页慢慢补，也可一次批量）。
3. 归档第一步（R24–R31 移入归档，24155 字节）——单独占一轮。
4. 主台账底库 83 → 105、待办池换新快照。
5. `cad2bim-final` 缺 description —— blocked（工具链无接口）。

## 九、口径快照

- 站点十三页：**十二页带结构化数据**（404 不出），只剩 gallery 缺。
- 图库 105、四处对齐；map 轮次表止于 57。
- 十三篇公开仓全部带入口块（主页仓为变体）。
