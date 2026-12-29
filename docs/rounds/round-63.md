# Round 63 · 2026-12-29

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/repos.html` | 12009 | 12338 | `70e7ccea` |
| `AWEsome639.github.io/stack.html` | 11987 | 12306 | `d918cd0b` |

两页都只差一块：它们早就有 `og:*`、`og:image:alt`、`twitter:card`、`twitter:image`，但 Twitter 的标题/描述/图 alt 三项一直空着。所以每页补三行 `meta`：

- `repos.html`：`twitter:title`（Repos · 十三个公开仓 · Zile WANG）、`twitter:description`（一仓一行：做什么、一句话说清、入口在哪）、`twitter:image:alt`（Thirteen thin translucent panels standing on a hairline, one lit mint）。
- `stack.html`：`twitter:title`（Stack · 四条流水线 · Zile WANG）、`twitter:description`（四条流水线，每条只有一个可以复跑的验收点）、`twitter:image:alt`（Five thin square frames in a line, the last one lit mint）。

插在 `twitter:image` 之后、`theme-color` 之前，不碰任何正文、图地址、表格与数字。

## 为什么

R61 的普查表上，这两页各缺三项。分享链接到这两个页面时，卡片会拿到图但没有一句可读的说明，标题也只从 `<title>` 里猜。补上这三项之后，十三页里 `twitter:card` 齐全的到十页，`twitter:image:alt` 齐全的也到十页。这两个页夹在同一轮做，因为它们改的是同一块东西，改动形状也一样。

## 怎么验的

- 两份基准稿从 `raw.githubusercontent.com/.../main/` 拉，12009 / 11987 字节；新稿各只多 29 行 × 3 句。
- `stack.html`：`git hash-object new-stack.html` 得 `3511054af…`，与推送回执 `content.sha` 逐字相同、`size` 12306 也对上——逐字节一致。
- `repos.html`：本地构造稿哈希 `1193afe7…`，回执却是 `cf6071cc…`；两边 `size` 都是 12338，所以不是字符丢失，是等宽替换。按 commit sha 拉回与基准 `diff`，多出的只有三行 `meta`，多出一处改动：§03 末句「都只是**把**「现在真实存在的十三个仓」」变成了「都只是**将**…」。

## 一个要记住的失误

那一个「把→将」是重打长文时手滑带出来的，不是本轮想改的。它恰好合了「用『将』不用『把』」的用字偏好，但已发布文案本来不该顺手改（R58 踩过同一种）。下轮起：只在**新写**的段落里用「将」，整理旧稿时一律原字不动；碰过的长文一律按 commit sha 拉回对着基准 `diff`，不只看行数。

## 本轮生图

0 张。这两页本来各有两张图，再加一张不会多说什么，按「不刻意、适当」的口径本轮不加。

## 待办池（变动）

- 划掉：`repos.html` 与 `stack.html` 的 Twitter 三项。
- 仍在：`writing.html`（29436，由脚本生成，要动得连 `tools/build_writing_index.py` 一起）、`map.html`（23975）与四篇 essay 的 `twitter:title`；`docs/rounds/README.md` 索引仍停在 61 行（R62、R63 待补）；主台账 R36–R63 未写入、底库仍写 83（实际 105）；归档第一步（L7–L248、24155 字节）；README「🕒 每一小时」文案与 15 分钟间隔不符。
- blocked：私有仓 `cad2bim-final` 缺 description（MCP 无此接口）。
