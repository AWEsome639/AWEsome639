# Round 113 · 地图页轮次表补五行，十八行刻上轴

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/KrDtSdnKls" alt="A hairline electric-blue baseline carrying a long row of thin translucent glass plates that rise steadily to the right, the last five taller with mint-lit top edges" width="880"></p>

<p align="center"><i>同一根轴，这一轮又添五行——最右五片，就是 108 到 112。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`map.html` 36549 → 38644（commit `e0987d64`）：

1. 轮次表在 107 行后接 108–112 五行，表体共 123 行，与目录里实际的分轮文件数对上。
2. 轴图图注「最新十三行」改为「最新十八行」。
3. 轴图后接 `KrDtSdnKls` 新图与图注（最右五片对应 108 到 112）。
4. 第六节末 `NLQldzKBMy` 之后接 `qnhBCnCA4f` 新图与图注，页尾「外链为 30 天签名票据」那句挪到新图图注上，不再重复两遍。

`sitemap.xml` 12594 → 13175（commit `9d836950`）：map 块补 `KrDtSdnKls`、`qnhBCnCA4f` 两张图，`<image:image>` 44 → 46，仍是 15 个 `<url>`。

## 为什么

这张表的轮次行从 R108 起就停着，一直停在 107——而索引页已经写到 112。地图页是全站的「清单页」，清单自己欠五行是最看不过去的欠账，所以这一轮将 108–112 一次补齐，而不是再拖。图注里那个「最新 N 行」的口径也跟着从十三推到十八，五行一行不少。

顺带将页尾反复出现两次的「外链为 30 天签名票据」收成一处：那句话写在最后一张图的图注上就够了，前面几张不必各喊一遍。

## 复核

- 回执 blob `b7e059c357987b4b0ddbd119266623d3d8777c44`、size 38644，与本地**逐位相同**——38.6KB 一次零漂字，是本账号单篇重推的最大体量。
- 按 commit sha 回拉 `cmp` **MAP-IDENTICAL**；`<tr><td>` 118 → 123 行，`<img>` 17 → 19 个，`figure.inline` 16 → 18 个。
- sitemap 回执 blob `b0b798c673958571a514440933daba7a8fdbcba`、13175，与本地逐位相同；按 commit sha 回拉 `cmp` **SITEMAP-IDENTICAL**，`ElementTree` 解析通过，46 张图 / 15 个 url。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `KrDtSdnKls` | 极细电蓝基线上密集排着极薄玻璃竖片，向右逐片升高，最右五片更高更薄、片顶泛薄荷绿，左上一道极淡斜光掠过 | map.html 轴图之后 |
| `qnhBCnCA4f` | 一片极薄的长方形玻璃板悬在细线支架上，板面刻着几道极细平行刻痕，最右一道内壁泛薄荷绿，右上方柔光斜掠 | map.html 第六节末 |

两张已备到本地 `covers/`（现 174 个）。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `e0987d64` | map 轮次表补 108–112 五行、轴图图注改十八行、两图落地（36549 → 38644） |
| `9d836950` | sitemap map 块补两张新图，44 → 46 张（12594 → 13175） |

## 待办池快照

- ✅ 地图页轮次表追平到 112、图注口径改十八行
- ✅ sitemap 与页面图数同步（46 张）
- ⬜ `now.html` 的「最近四轮」还停在 107–110，需换到 109–112；台账份数仍七十五
- ⬜ 主页 `README.md`「每一刻钟」计数仍一百一十，需推到一百一十二
- ⬜ 主台账 41KB 无部分 patch 接口，R36–R113 均未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ `writing.html` 脚本生成、需 `gh` 登录：blocked（第三十三轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 88 轮）
