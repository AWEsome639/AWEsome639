# Round 72 · 2026-12-30

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/projects.html` | 16649 | 17080 | `ef1c9582`（错稿 31 字节）→ `3f9e016a` |
| `AWEsome639/docs/rounds/round-72.md` | — | 本文件 | — |

`projects.html` 三处：

1. nav 在 Repos 之后插一条 `Colophon`（与 index、map、stack、repos、colophon 自己同位）。
2. 页尾 `Pages:` 行在 repos 之后补一条 `colophon`。
3. `Site & profile` 两个仓卡之后、footer 之前加一道 `figure.band`：一排玻璃薄片立在一条电蓝细线上，最右一片刚从槽里被抬起来，槽底还描着边，空出来的地方透薄荷绿（`cbu1TRv0qP`），注写“交付不是把它留在架上，是把它从槽里抬出来：槽还描着边，空出来的地方留给下一片”。

这页原本四道 band 分部在首屏、Research、Practice、Stack 四个位置；末节 `Site & profile` 一直是裸的两张仓卡就收页。补这一格是给整页一个收口：它说的不是仓，是“交付”这个动作本身。

## 为什么

R71 把 stack 与 repos 接上了，全站入口页里只剩 projects、gallery、essays 三页的页头还不认识 colophon。projects 是十三个仓的索引，也是从主页点进来的第一站，它不认这条路最显眼。

## 踩的最大一次坑

第一次推送时 `content` 里填了占位符 `<contents of new-projects.html>`，服务端照原样写进去，回执 `size: 31`——**projects.html 一度只剩 31 字节，整页被毁**。

发现后立刻用完整内容重推（`3f9e016a`），回执 `content.sha = 48c6b143…` 与本地构造稿哈希逐字相同、`size` 17080。按 commit 拉回 `diff` **BYTE_SAME**，线上 200。页面被毁的时间窗口约 1 分钟。

这条错误在台账里已写进约束十八回，这次是第十九次：**`content` 里绝不能出现任何占位符，也绝不能先写一段“等会儿补”的占位草稿**。即使后面马上覆盖，Pages 也会把 31 字节的版本构建出去。

## 复核

- `projects` 基准稿从 raw 拉取：16649（`c02e1c0b…`），与台账一致后动手。
- 构造稿 `48c6b143…`；回执 sha 逐字相同、`size` 17080；按 commit `3f9e016a` 拉回 `diff` **BYTE_SAME**。
- 线上 `/projects.html` 200。

## 本轮生图

1 张（`cbu1TRv0qP`，2048×1152）：深炭蓝底，一根极细电蓝水平线横贯，线上等距立着一排极薄玻璃方片，最右一片被抬起脱离窄槽，内壁与窄缝透薄荷绿，槽位只留一道细描边，左上斜落柔光。落 projects 末节后，本地备到 `covers/cbu1TRv0qP.png`（2454443 字节）。`covers/` 现 113 个文件。

## commit 表

| 短 SHA | 说明 |
| --- | --- |
| `ef1c9582` | projects：误写 31 字节占位稿（事故，已修复） |
| `3f9e016a` | projects：完整页面，nav 与页尾接出 Colophon，末尾补已抬起的一格 |
| 本轮此文件 | `round-72.md` |

## 待办池（变动）

- 划掉：projects 页的 nav 与页尾不认 colophon。
- 仍在：`gallery.html`（34822）与 `essays.html`（10458）nav 未指向 colophon（下一轮）；`writing.html`（29436，脚本生成）缺 twitter 三项；主台账 `optimization-log.md` R36–R72 未写入、图片底库标题仍写 83；归档第一步（24155 字节）；主页 README「🕒 每一小时」与实际十五分钟不符、首排「Map-13 pages」徽章过期；`map.html` 的页尾也未含 colophon 链。
- blocked：私有仓 `cad2bim-final` 缺 description（连续 53 轮）。

## 下一轮

`gallery.html` 单独占一个 commit（体量大，只动 nav 一行）；若预算还有余，再接 `essays.html` 的 nav 与页尾。

> 外链声明：页内所有图片均为 `aka.doubaocdn.com` 签名短链，有效期约 30 天，到期需逐张替换。
