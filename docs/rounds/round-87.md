# Round 87 · projects.html 终于也数到十五

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/b3qnCnjMlj" alt="一张倾斜的极细网格，线汇成一排小节点，最右几枚泛薄荷绿" width="880"></p>

<p align="center"><i>十五页摄在同一张网格上，每页一格，线从格子边上连出去。</i></p>

## 改了什么

### `projects.html` 17080 → 17662（commit `38e9efe1`，blob `9b0a7341`）

这一页之前其实没有「十四页」字样——它只是列了六个页面名（home / repository index / writing archive / essay series / stack / visual gallery），十四、十五都没提。所以不是改数字，是把它换成真正的全量清单。四处改动：

1. 导航插 `<a href="now.html">Now</a>`（Colophon 之后、GitHub 之前），与其他页对齐；
2. 「Site & profile」里站点仓那段改写成十五页全量叙述：home、本仓索引、写作归档、四篇 essay、stack、gallery、map、colophon、Now；
3. head 补 `twitter:image:alt`（之前只有 og 那一份）；
4. footer 的 Pages 行尾补上 now，并在 Site 节末尾接一张新图 `b3qnCnjMlj` 作页尾图注。

### 为什么先改这一页

主页、`index`、`404`、`map`、`now` 五处在 R84–R86 已经收平到十五页，就差这个仓库索引页还拿着旧口径。一个自称「全部仓库」的页面，自己关于站点的描述却是六页时代的，对不住它标题里那个 Complete。

## 复核

拉 commit `38e9efe1` 回拉全文与线上旧稿 `diff`，出现的只有四处预期改动，其余逐行一致（本页 300 行，一次成）。回执 size 17662、`content.sha` `9b0a7341…`，与本地现算哈希一致。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `b3qnCnjMlj` | 倾斜极细网格，线汇成一排小节点，最右几枚泛薄荷绿 | `projects.html` Site 节末尾 + 本文件页首 |

本地 `covers/` 已收（现 136 个）。短链为 30 天签名票据，到期要换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `38e9efe1` | projects.html：补 Now 导航、十五页全量叙述、twitter:image:alt、新图与 footer（17080 → 17662） |
| `02968d0c` | （R86 遗留）docs/rounds/round-86.md 新建，已在上轮推送 |

## 待办池快照

- ✅ 十五页口径：`README.md` / `index.html` / `404.html` / `map.html` / `now.html` / `projects.html` 六处全部收平
- ⬜ 分轮索引 `docs/rounds/README.md` 第 82 行占位与 83–86 四行、份数四十六：下轮重点
- ⬜ `sitemap.xml` 里 index 与 projects 的 lastmod 仍停在 12-29（两页都已重写），且 projects 块只有一张图，应补 `b3qnCnjMlj`
- ⬜ `now.html` 第 105 行「先将」与旧稿「先把」不同（R86 手打漂字），按旧句原字不动先例暂不回推
- ⬜ `map.html` 轴图图注「最近二十行」为 R85 漂字，待与别页同轮一起修
- ⬜ 主台账 41KB，无局部 patch 接口，拆分仍按原三步排
- ⬜ `writing.html` 由脚本生成：blocked（第十一轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 66 轮）
