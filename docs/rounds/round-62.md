# Round 62 · 2026-12-29

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/gallery.html` | 32852 | 34822 | `afc09790` |

1. `<head>` 补六项。`og:image:alt`（“A wall of thin translucent frames, one frame lit mint along its inner edge”）、`twitter:card=summary_large_image`、`twitter:title`、`twitter:description`、`twitter:image`、`twitter:image:alt`。原先这页只有 `og:type/url/title/description/image` 五项，社交抓取拿到的是无描述的裸图。
2. 页尾（计数脚本之前）插一段 `application/ld+json`，`@graph` 两个节点：
   - `ImageGallery`：`url` / `name` / `description`（105 张、一套语言）/ `inLanguage=zh-CN` / `isPartOf` 指向站点 `#website` / `author` Person（Zile WANG、王子乐、主页 URL、sameAs GitHub）/ `about` 写明「原创抽象构图，无文字、字母、数字、logo、水印与真人肖像，每张只在一处出现」/ `keywords`。
   - `BreadcrumbList`：Home → Gallery 两个 `ListItem`，给导航链一个机器可读的版本。

## 为什么

R61 把十三页逐页数过一遍 `ld+json` / `og:image:alt` / `twitter:title`，结论是只剩 `gallery.html` 一处全缺（既无结构化数据，也无 alt 与 twitter 三项）。图库页内容本身就是一堆图片，语义上最适合挂 `ImageGallery`——比 `WebPage` 或 `CollectionPage` 都更贴。所以这轮专攻这一页，不夹带别的文件改动，出问题时范围清楚。

## 怎么验的

- 本地基准稿取自 `raw.githubusercontent.com/.../main/gallery.html`，32852 字节，与 R61 记的字节数一致。
- 新增块用字符串替换插入，另存 `new-gallery.html`；把新增块从新稿里删掉再与基准 `diff`，完全还原——证明其余 32852 字节一字未动（105 个 `figure`、105 条 `alt`、105 条短链、页尾自算脚本、`footer` 文案都在其中）。
- `git hash-object new-gallery.html` 得 `b9d7756f286358f21fa1c203eb434160bfc6176a`；推送回执的 `content.sha` 正是这个值，`size` 也是 34822。两边相等即逐字节相同，比事后 `diff` 更硬的证据。
- `json.loads` 解析新增 `ld+json` 通过；两个节点、`@id` 唯一。

## 本轮生图

0 张。理由：图库已经是 105 张，且这页的计数由脚本按真实 `figure` 数量自算、页首横幅的 caption 又写死了「一百零五张」，此刻往里加一张会让页内口径打架。按「不刻意、适当」的口径，本轮不加。

## 待办池（变动）

- 划掉：`gallery.html` 结构化数据与 `og:image:alt`（本轮完成，十三页里十二页已有 `ld+json`）。
- 仍在：`index.html` 缺 `og:image:alt` / `twitter:image:alt`（已有 `twitter:card`）；主台账 R36–R62 未写入、底库仍写 83（实际 105）；归档第一步（主台账 L7–L248 的 R24–R31 转归档，24155 字节）；README「🕒 每一小时」的文案仍写「每小时」，实际间隔已 15 分钟。
- blocked：私有仓 `cad2bim-final` 缺 description——MCP 无改仓库描述的接口，连续 48+ 轮。
