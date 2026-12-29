# Round 83 · 新建 now.html，sitemap 收录

日期：2026-12-30

## 改了什么

| 文件 | 推前 | 推后 | 改了什么 |
|---|---|---|---|
| `now.html` | 0 | 7778 | 新开一页：这一站此刻在做什么——四件在动的事、最近三轮、还欠着的三条 |
| `sitemap.xml` | 7530 | 7871 | 收录 `now.html`，`changefreq` 写 `daily`、配图 `ivw1UqvP5Z` |
| `docs/rounds/round-83.md` | — | 本文件 | 本轮记录 |

## 为什么开这一页

十四页里，index 像简历，404 是迷路的落点，colophon 讲这个站怎么长出来的——唯独没有一页只写**此刻手上的活**。这一页将履历那一套全部拿掉，只留四件在动的、最近三轮、和还没做完的三条。

它自己也会过时，所以页尾写了「最后更新」的具体日期，不当成永不改的静态页。

## 这一页怎么排的

`tag` 一行 → `h1` → 两句导语 → 十个入口的导航条 → 页首图 `ivw1UqvP5Z`（环上三处节点各一点光，图注「写、跑、记，三处同时亮着这一轮才算走完」）→ 四件在动的（One More 的 355 与 394 目标、数据竞赛的 84 项与 18 个名次、这个站的十四页与四篇 essay、台账的四十六份单轮记录）→ 最近三轮（R80 / R81 / R82 各一条，链到 raw 上的 md 原文）→ 还欠着的三条 → 页尾一句题铭同一句「碎片时间，来一局。」

head 比 404 全：`canonical`、`description`、og 五项、twitter 五项，另加一段 `WebPage` JSON-LD，带 `dateModified` 与 `isPartOf`。404 是 `noindex`，这一页是有意让人搜到的，所以元信息写满。

## 复核

- `now.html` 按 commit `d3835713` 拉回：7778 字节，blob `a168d8a1`，与推送回执一致。
- `sitemap.xml` 按 commit `59f79371` 拉回：7871 字节，blob `e892f63c`，`ET.parse` 通过，15 个 `<url>`、25 个 `<image:image>`；与本地构造稿只差文件末尾一个换行——服务端补的，渲染无害。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `ivw1UqvP5Z` | 一条极细闭合回路上三处节点被点亮，一处薄荷绿、两处电蓝 | `now.html` 页首 banner 与 og / twitter 图 |

本地 `covers/` 已收这张。短链为 30 天签名票据，到期要换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `d3835713` | 新建 `now.html`（0 → 7778） |
| `59f79371` | sitemap 收录 `now.html`（7530 → 7871） |

## 待办池快照

- ✅ `now.html` 已建、已收录进 sitemap
- ⬜ 十五页口径还没铺开：index / 404 / map / projects 的页面清单与导航仍写十四页，下轮起逐页收平
- ⬜ 分轮索引第 82 行还写着「（15238 → 见本轮）」，第 83 行也未补
- ⬜ 主台账 41KB，无局部 patch 接口，整篇重推风险不可接受，拆分仍按原三步排（第一步 R24–R31 进归档）
- ⬜ `writing.html` 由脚本生成，nav 无 Colophon、缺 twitter 三项：blocked（第七轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 62 轮）
