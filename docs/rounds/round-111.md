# Round 111 · 主页计数推到一百一十，now 换 107–110，sitemap 跟上

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/FEOU2cnJFF" alt="A hair-thin electric-blue line passing horizontally through the centre of a very thin translucent glass disc, one short stretch of its rim glowing mint" width="880"></p>

<p align="center"><i>一根细线穿盘而过，盘沿只亮一小段——这一轮是将主页、Now、sitemap 三处的计数同时往前推一格。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`README.md` 18405 → 18628（commit `632b8916`）：

1. 「每一刻钟」第四条「到 Round 108 为止已经跑了一百零八轮」改为「到 Round 110 为止已经跑了一百一十轮」。
2. 段末 `P7tt8VwSjL` 图后接 `FEOU2cnJFF` 新图，全文 `<img>` 42 → 43。

`now.html` 12927 → 13512（commit `a383029e`）：

1. 「最近四轮」清掉 105、106 两条，补进 109、110 两条，四行仍是 107–110。
2. 「台账」一条里「七十三份单轮记录」改为「七十五份」。
3. 还欠着的三条：writing.html 连续二十八 → 三十轮 blocked；cad2bim-final 连续八十三 → 八十五轮 blocked。
4. 四轮区末尾 `UE6G2YKxoG` 图后接 `Ug5jYFAb7j` 新图与图注，12 figure/12 img → 13/13。

`sitemap.xml` 12344 → 12594（commit `c68c4808`，订正 `565d2983`）：now 块补 `Ug5jYFAb7j` 一条，43 → 44 张图。

`docs/rounds/round-111.md`：本份。

## 为什么

三处的计数彼此咬着：README 写的轮数、Now 的四轮、sitemap 的图记录，任何一处落后一轮读者就会看到两个不同的数字。所以这轮不添新页，只将三处对齐——先把最显眼的主页计数推上去，再让 Now 的窗口滑到 107–110，最后补 sitemap 那条图。

## 复核

- README：回执 blob `d408845e`、size 18628，与本地**逐位相同**；按 commit sha 回拉 `cmp` **README-IDENTICAL**；`<img>` 43 个。
- now：回执 blob `74e6d5a2`、size 13512，与本地**逐位相同**；按 commit sha 回拉 `cmp` **NOW-IDENTICAL**；13 个 `figure.banner` 与 13 个 `<img>`。
- sitemap：首推 `c68c4808` 在 essay-payoff 的图注里将「陡」写成「陟」（等长漂字，size 同为 12594、blob `5fa8a40c` ≠ 本地）；用该 blob 重推得 `565d2983`，回执 blob `052b8a24` 与本地逐位相同，回拉 `cmp` **SITEMAP-IDENTICAL**；`ElementTree` 解析通过，15 个 `<url>`、44 个 `<image:image>`。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `FEOU2cnJFF` | 极细电蓝细线横向穿过一片极薄半透明玻璃圆盘的圆心，盘沿只一小段泛薄荷绿 | `README.md` 每一刻钟段末 |
| `Ug5jYFAb7j` | 三根极细电蓝细柱并排在深色基面上，中间柱顶挑出一片薄玻璃片，片下缘泛薄荷绿 | `now.html` 最近四轮区末尾 |

两张已备到本地 `covers/`（现 170 个）。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `632b8916` | README：计数推到一百一十轮、段末接 `FEOU2cnJFF`（18405 → 18628） |
| `a383029e` | now：最近四轮换 107–110、台账七十五份、blocked 三十/八十五、末尾接 `Ug5jYFAb7j`（12927 → 13512） |
| `c68c4808` | sitemap：now 块补 `Ug5jYFAb7j`（12344 → 12594，43 → 44 图；同轮被下一版取代） |
| `565d2983` | sitemap：一处等长误字（陟→陡）改回，定稿 blob `052b8a24` |

## 待办池快照

- ✅ 主页 README 计数推到 110、Now 换到 107–110、sitemap 图记录对齐 44 张
- ⬜ 主台账 41KB 无部分 patch 接口，R36–R111 均未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ `writing.html` 脚本生成、需 `gh` 登录：blocked（第三十一轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 86 轮）
