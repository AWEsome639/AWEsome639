# Round 62 · 2026-12-29

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/gallery.html` | 32852 | 34822 | `afc09790` |
| `AWEsome639.github.io/index.html` | 14307 | 14530 | `27413af6` |

### 1. `gallery.html`：图库页第一次有结构化数据

1. `<head>` 补六项。`og:image:alt`（“A wall of thin translucent frames, one frame lit mint along its inner edge”）、`twitter:card=summary_large_image`、`twitter:title`、`twitter:description`、`twitter:image`、`twitter:image:alt`。原先这页只有 `og:type/url/title/description/image` 五项，社交抓取拿到的是无描述、无替代文本的图。
2. 页尾（计数脚本之前）插一段 `application/ld+json`，`@graph` 两个节点：
   - `ImageGallery`：`url` / `name` / `description`（105 张、一套语言）/ `inLanguage=zh-CN` / `isPartOf` 指向站点 `#website` / `author` Person（Zile WANG、王子乐、主页 URL、sameAs GitHub）/ `about` 写明「原创抽象构图，无文字、字母、数字、logo、水印与真人肖像，每张只在一处出现」/ `keywords`。
   - `BreadcrumbList`：Home → Gallery 两个 `ListItem`，给导航链一个机器可读的版本。

### 2. `index.html`：首页社交卡片补齐 alt，latest 块跟上本轮

1. `<head>` 补两项：`og:image:alt`、`twitter:image:alt`，指向那张首屏图（`C1esD1A2tU`），之前只有图地址、没有替代文本。
2. `.latest` 三行换成第 61–62 轮的真实内容（图库与项目页各自补上结构化数据，十三页里十二页已有 `ld+json`）。旧文案还停在「轮次表补到第 57 行」，与页面实际进度差三轮，属于自撰文案，可以改；里面的数字、外链一个未动。

## 为什么

R61 将十三页逐页数过一遍 `ld+json` / `og:image:alt` / `twitter:title`，结论是只剩 `gallery.html` 一处全缺。图库页内容本身就是一堆图，语义上最适合挂 `ImageGallery`（比 `WebPage` 或 `CollectionPage` 都找一个更贴的）。首页只差 alt，顺手补上，同时把落后的 latest 换掉。两个页各白一个 commit，出问题时候范围清楚。

## 怎么验的

- 基准稿均取自 `raw.githubusercontent.com/.../main/<path>`：`gallery.html` 32852、`index.html` 14307，与 R61 记的字节数一致；两个基准的 `git hash-object` 也与线上现有 blob sha（`601d7b18…`、`0d1252a8…`）相同。
- 新增块用字符串替换插入，另存 `new-*`；将新增块从新稿里删掉再与基准 `diff`，完全还原——其余字节一字未动（105 个 `figure`、105 条 `alt`、105 条短链、六项统计数字、`footer` 都在其中）。`diff` 只出现预期的那几行。
- `git hash-object new-*` 得两个 sha，与推送回执的 `content.sha` 逐字相同，`size` 也对（34822、14530）。两边相等即逐字节相同，比事后 `diff` 更硬的证据。
- 新增 `ld+json` 过 `json.loads`；两个节点 `@id` 唯一。

## 本轮生图

0 张。理由：图库已经是 105 张，且这页的计数由脚本按真实 `figure` 数量自算、页首横幅的 caption 又写死了「一百零五张」，此刻往里加一张会让页内口径打架。按「不刻意、适当」的口径，本轮不加。

## 待办池（变动）

- 划掉：`gallery.html` 结构化数据与 `og:image:alt`；`index.html` 的 `og:image:alt` / `twitter:image:alt`。十三页里十二页已有 `ld+json`。
- 仍在：`writing.html` / `stack.html` / `map.html` / `repos.html` / 四篇 essay 与 `essays.html` 缺 `twitter:title`；主台账 R36–R62 未写入、底库仍写 83（实际 105）；归档第一步（主台账 L7–L248 的 R24–R31 转归档，24155 字节）；README「🕒 每一小时」的文案仍写「每小时」，实际间隔已 15 分钟。
- blocked：私有仓 `cad2bim-final` 缺 description——MCP 无改仓库描述的接口，连续 48+ 轮。
