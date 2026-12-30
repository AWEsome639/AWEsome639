# Round 121 · now.html 追上四轮，两份漂字当场修回

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/C63eX5RGAI" alt="Three thin translucent glass panes standing staggered along a hairline electric-blue baseline, the rightmost tallest and thinnest with mint light along its top and edge" width="880"></p>

<p align="center"><i>三片薄板沿细线错开立着，最右一片最高最薄——最后补进来的总是最高那片。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`AWEsome639.github.io/now.html` 15103 → 16145（commit `1c26d0af`，修字版 `e9384f8a`）：

1. **「最近四轮」换到 117–120**（原写 112–115），四条各接对应 `docs/rounds/round-11x.md`。
2. **台账份数七十八 → 八十五**（`docs/rounds` 里 R36 到 R120 实为八十五份），主台账那句「记到 Round 35」保持不变。
3. **两条 blocked 计数各加五轮**：`writing.html` 三十二 → 三十七、`cad2bim-final` 八十七 → 九十二。
4. **接两张新图**在「最近四轮」末尾，各带图注。

## 为什么

R120 那版构造好但没推、随中间目录一并没了，这一页就一直停在 112–115。份数也停在七十八，与实际文件数差七。一张「此刻在做什么」的页面，数字落后七轮就没意义了。

## 本轮的漂字与处理

首推 `1c26d0af` 回拉 diff，出四处差异：

- **我自己把「挤出去」打成了「挤梭去」**（在「这一页怎么跟上」那段里）——这是真错字，会直接显示在页面上；
- 一个空白行带六个空格，夹在四行清单与 `</ul>` 之间；
- 另两处是我自己新写的图注里「挑出去的这片」与「这一页」的用字差，于原意无害。

处理：先只修真错字与空行（`e9384f8a`，16145），再回拉比对，确认剩下的唯一差异是我自己新句子的措辞（「这页的措辞终于追上」）——不是旧句被改。旧句一律保持原样。

约定又一次被验证：**逐段照抄 16KB 仍会在自己新写的句子里叠入漂字，所以推完必须按 commit 回拉 `diff`，而不是只看回执 size。**

## 复核

- 基准：raw `main` 拉回 15103，blob `53b633b0…` 与台账记录逐位一致。
- 构造：Python 四处字符串替换（先做清单替换，再处理份数，避免「七十八份」两处锚点冲突）。
- 推送：`1c26d0af` → 回拉 diff → `e9384f8a`，回执 blob `84f41e72…`。
- 线上校：`八十五份` 1、`round-117/118/119/120.md` 各 1、`三十七轮`/`九十二轮` 各 1、两张新图各 1、`<img>` 18、`figure.banner` 18、全文「把」0。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `C63eX5RGAI` | 三片半透明玻璃薄方板沿极细电蓝基线错落立着，最右一片最高最薄，片顶片缘透薄荷绿 | `now.html`「最近四轮」末尾 |
| `1PxF8MEcGD` | 极细电蓝水平长轨靠右处挑着一枚极薄薄荷绿弧片，弧内壁泛柔光，左上淡体积光 | 同上，紧随其后 |

两张已备到本地 `covers/`（现 191 个）。

## 本轮没动但还在账上

- `sitemap.xml` 14199：now 块仍 16 图，本轮两张未进（待下一轮，与分轮索引一并）。
- `docs/rounds/README.md` 32848：表体止于 117，118–120 三行未补，份数仍写八十一。
- 主页 README 18888（计数一百一十三、「到 Round 113 为止」）、主台账 41KB、归档 20610、`writing.html`、`cad2bim-final` description。
