# Round 106 · 还上一轮欠的两条，索引补上两行

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/qZxWs4eb7O" alt="A long thin slot holding dozens of translucent glass slats, two narrow new plates standing at the far right, one mint one electric blue" width="880"></p>

<p align="center"><i>槽里快排满了，最右两片刚插进去——上一轮欠的两条，就是那两片。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`sitemap.xml` 11079 → 11591（commit `0ebf634a`）：now 块在 `c0VLpMBl7E` 后补 `EU7TgqzPN8`，map 块在 `H7DxJKNnxM` 后补 `P3eUR6hPup`。`<url>` 仍 15 条，`<image:image>` 38 → 40 条。

`docs/rounds/README.md` 23096 → 24187（commit `337d7d16`，收正后 `faa440ee`）：

1. 份数句改「Round 36 到 Round 105，共七十份」。
2. 表体 103 行后一次补进 104、105 两行。
3. 第一图图注「六十八根 / 最右十二根 / 十二行」改「七十根 / 最右十四根 / 十四行」。
4. 合并第三步改到 `round-105.md`（七十份）。
5. `K7b5lZUC9i` 图注后接 `HihVoKmQ1J` 与其图注。

## 为什么

上一轮将 sitemap 拆到本轮，本轮第一件事就把它还上：now 与 map 各多一张图，搜索引擎能看见的是页面上真实存在的图，欠一轮就是两张图在外面漂。索引是本目录的门牌，表体少两行，新读者会以为第 103 轮就是最近一轮。

## 复核

- sitemap：回执 blob `cad27c91`、size 11591，与本地逐位相同；`ElementTree` 解析通过，15 条 `<url>`、40 条 `<image:image>`；按 commit sha 回拉 `cmp` **SITEMAP-IDENTICAL**。
- 索引：首推回执 blob `9d11bd2b`（size 24187 与本地相同）但逐字节 `diff` 抽出两处**等长漂字**——第 75 行「gates 因把原文」被打成「因将原文」、第 150 行「Round 72 因此把」被打成「因此将」。两处都是自己的用字习惯污染了旧句，同轮以该 blob 整篇重推复原，回执 blob `455a76a3`、size 24187，与本地**逐位相同**；再按 commit sha 回拉 `cmp` **ROUNDS-IDENTICAL**。

这两处正好落在自己立下的约定 19 上：旧句的「把」一律按基准稿原字不动。size 查不出等长漂字，只有 `diff` 能。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `HihVoKmQ1J` | 细基线密布刻度，右端三道更高刻线各顶一点薄荷绿，一条电蓝长弧斜落到最后一道 | `docs/rounds/README.md` 表区末尾 |
| `qZxWs4eb7O` | 细长槽内几十片玻璃竖片，最右并立两片新片，一泛薄荷绿一偏电蓝 | 本文页首 |

两张均已备到本地 `covers/`（现 160 个）。短链为 30 天签名票据，到期要换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `0ebf634a` | sitemap：now 块补 `EU7TgqzPN8`、map 块补 `P3eUR6hPup`（11079 → 11591） |
| `337d7d16` | 索引：表体补 104、105 两行、份数七十、图注与合并第三步同步、表区末尾落新图（23096 → 24187） |
| `faa440ee` | 索引：两处旧句用字复原（把），回拉 ROUNDS-IDENTICAL |

## 待办池快照

- ✅ `sitemap.xml` 收进 R105 两张新图（now 块与 map 块），上一轮欠账清零
- ✅ 索引表体追平到 105、份数与图注同步
- ⬜ 主页 README「每一刻钟」段仍到一百零三轮，未计入 104、105
- ⬜ 主台账 41KB 无局部 patch 接口，R36–R106 均未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ `writing.html` 脚本生成、需 `gh` 登录：blocked（第二十七轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 81 轮）
