# Round 88 · 分轮索引一次补完六行，sitemap 跟上

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/DTpOXaIv2W" alt="一本薄册展开，左页刻满细模线，右页只刻了开头几道，右页下缘泛薄荷绿" width="880"></p>

<p align="center"><i>左页早就写满了，右页刚开头——这一轮要做的就是把右页那几行补上。</i></p>

## 改了什么

### `docs/rounds/README.md` 16448 → 17790（commit `f0b11daf`，blob `b8e2d508`）

这处欠了六轮。四处改动：

1. 第 82 行末尾的占位「（15238 → 见本轮）」改成真值 16448；
2. 表体一次补上 83、84、85、86、87、88 六行（按约定 8，欠两行以上就一次补完，不一轮一行地追）；
3. 正文「Round 36 到 Round 81，共四十六份」改「到 Round 88，共五十三份」，表下图注与合并计划第三步（`round-81.md` → `round-86.md`、四十六份 → 五十三份）同步改。

现在这个索引的份数、行数、合并计划三处口径终于一致了。

### `sitemap.xml` 7871 → 8084（commit `d525e459`，blob `32999b10`）

两件事：`index` 与 `projects` 的 lastmod 从 12-29 收到 12-30（两页都已重写）；projects 块补上 R87 那张 `b3qnCnjMlj`。其余 13 个 `<url>` 一字未动。

## 复核

- 分轮索引：按 commit `f0b11daf` 回拉与旧稿 `diff`，出现的只有上述四处，没有多余漂字。
- sitemap：按 commit `d525e459` 回拉 `diff`，只剩两行 lastmod、一个 image 块与末尾换行差异（服务端未补末尾换行，渲染无碍）。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `DTpOXaIv2W` | 薄册展开，左页刻满细模线、右页只刻开头几道、右页下缘泛薄荷绿 | 本文件页首 |

本地 `covers/` 已收（现 137 个）。短链为 30 天签名票据，到期要换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `f0b11daf` | docs/rounds/README：补 83–88 六行、份数改五十三、清第 82 行占位、合并第三步推到 round-86（16448 → 17790） |
| `d525e459` | sitemap：index 与 projects 的 lastmod 收到 12-30，projects 块补上 R87 新图（7871 → 8084） |
| — | 本文件（round-88.md）单独一个 commit |

## 待办池快照

- ✅ 分轮索引：占位已清、83–88 六行已补、份数五十\_三与合并计划同步
- ✅ sitemap：十五个 `<url>` 的 lastmod 已全部跟到最近一次改写
- ✅ 十五页口径：六处页面已全部收平（R84–R87）
- ⬜ `map.html` 轴图图注「最近二十行」为 R85 漂字，待修
- ⬜ `now.html` 第 105 行「先将」与旧稿「先把」不同，按旧句原字不动先例暂不回推
- ⬜ 主台账 41KB，无局部 patch 接口，拆分仍按原三步排（第 1 步 R24–R31 共 24155 字节，需单独占一轮）
- ⬜ 主台账图片底库仍写 83，实际 gallery 105、`covers/` 137，待合并那一轮一并改
- ⬜ `writing.html` 由脚本生成：blocked（第十二轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 67 轮）
