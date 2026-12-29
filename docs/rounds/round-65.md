# Round 65 · 2026-12-30

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/sitemap.xml` | 4915 | 5286 | `e4eb4bf9` |
| `AWEsome639.github.io/404.html` | 5583 | 5777 | `162acc7c` |

两处都是为了把 Round 64 新建的 `colophon.html` 接进站里：

- `sitemap.xml`：`<loc>` 十三个 → 十四个。新条目 `priority` 0.6、`changefreq` monthly、`lastmod` 2026-12-30，`image:loc` 用本页首图 `y6vRvnF1H2`。插在 `map.html` 之后、`onemore-privacy/` 之前，其余十三条一个字节未动。
- `404.html`：`nav.links` 的 Repos 之后加一枚 `Colophon` 按钮，`ul.pages` 在 One More · 隐私 之前插一行（十三行 → 十四行）。

## 为什么

新建一页之后最容易落下的就是“没人知道它在”：站点没导航栏组件，每页的链接都是写死在各自 HTML 里的，所以先从两处成本最低的入口接上。404 页的页面表本来就是这个站唯一一张逐页清单，它先认这一页，比等以后改十三页的导航要快。sitemap 则是给搜索看的，不收录等于告诉爬虫这页不存在。

## 本轮生图

0 张。上一轮刚落地两张，本页暂无新增位置，按「不刻意、适当」的口径留空。

## 怎么验的

- 基准稿均从 raw 拉：sitemap 4915（`8423f8d0…`）、404 页 5583（`af434a7e…`），与已知线上哈希一致后才动手。
- 本地现算：sitemap `3e228f91…`、404 `fe36961e…`；两份推送回执的 `content.sha` 与 `size`（5286 / 5777）均与本地逐字相同——逐字节一致。
- `diff` 只会看到新增行：sitemap 多十条新条目的行，404 页多两行（一个 `nav` 链接、一个 `li`）。

## 待办池（变动）

- 划掉：sitemap 未收录 colophon；404 页页面表停在十三行。
- 新开出：① 其余十三页的 `nav` 均未指向 colophon（每页都要整篇重推，接下来分两三轮做，先从 `map.html` 与 `index.html` 开始）；② `map.html` 的页面清单也是一张逐页表，同样停在十三行；③ 首页 `.latest` 还是 R61–62 的内容，未跟进 R64–65。
- 仍在：`docs/rounds/README.md` 索引停在 61 行（62、63、64、65 四行未补，份数仍写二十六）；`map.html` 与 `writing.html` 的 `twitter:title`；主台账 R36–R65 未写入、底库仍写 83（实际 105 已在 gallery）；归档第一步（L7–L248、24155 字节）；主页 README「🕒 每一小时」文案与实际间隔不符。
- blocked：私有仓 `cad2bim-final` 缺 description（MCP 无此接口，连续 50+ 轮）。

## 下一轮

把索引一次补到 65 行（四行一起补、份数改三十），再看 `map.html` 的页面清单加上 colophon 那一行。
