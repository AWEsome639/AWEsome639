# Round 110 · sitemap 还清一张图，分轮索引推到 109

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/SVoTDQRlwD" alt="Two thin translucent glass sheets hanging on a hair-thin vertical electric-blue axis, one above the other, the upper one's edge glowing mint" width="880"></p>

<p align="center"><i>一根竖轴上挂着两枚薄片，一上一下——上一轮点明要拆的两笔，这一轮一起销掉。外链为 30 天签名票据，到期需替换。</i></p>

## 改了什么

`sitemap.xml` 12109 → 12344（commit `89c10d18`）：

1. now 块补上 `UE6G2YKxoG` 一条（该块第十一张），全文 `<image:image>` 42 → 43。

`docs/rounds/README.md` 25193 → 26255（commit `a557be8e`）：

1. 「Round 36 到 Round 107，共七十二份。」改为「Round 36 到 Round 109，共七十三份。」
2. 表体补 108、109 两行，接在 107 那行之后，表体至此 36–109 共 74 行。
3. 表后第一张图注改「七十三根竖线，最右十七根是最近几轮补上的十七行」。
4. 表区末尾接 `SAusKJ4hXm` 新图与图注，全篇 `<p align="center">` 17 → 19。
5. 合并计划第三步推到 `round-109.md`（七十三份）。

`docs/rounds/round-110.md`：本份（`c7475db9`）。

## 为什么

两笔都是上一轮末尾点明要拆到下一轮的欠账：sitemap 少一条图记录，读者端解析到的 `image:loc` 就比页面实际挂的图少一张；索引少两行，读者按 108、109 去点会撞空。趁着两篇都还是十几 KB 的文本，同一轮收干净，比再拖一轮便宜。

## 复核

- sitemap：回执 blob `fe03af42`、size 12344，与本地**逐位相同**；按 commit sha 回拉 `cmp` **SITEMAP-IDENTICAL**；`ElementTree` 解析通过，15 个 `<url>`、43 个 `<image:image>`。
- 索引：回执 blob `5fbe2585`、size 26255，与本地**逐位相同**；按 commit sha 回拉 `cmp` **ROUNDS-IDENTICAL**；`<p align="center">` 19 对 19 合，表体 74 行自 36 连续到 109。
- 两篇均一次零漂字。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `SAusKJ4hXm` | 极细电蓝水平基线上薄玻璃竖片向右渐高，最右两片更高更薄、边沿泛薄荷绿 | `docs/rounds/README.md` 表区末尾 |
| `SVoTDQRlwD` | 一根极细竖轴上挂着两枚薄玻璃片一上一下，上方一枚边缘泛薄荷绿 | 本份页首 |

两张已备到本地 `covers/`（现 168 个）。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `89c10d18` | sitemap：now 块补 `UE6G2YKxoG`（12109 → 12344） |
| `a557be8e` | docs/rounds：补 108、109 两行、份数七十三、表区末落 `SAusKJ4hXm`（25193 → 26255） |
| `c7475db9` | docs/rounds：新增 round-110.md |

## 待办池快照

- ✅ sitemap 还清 `UE6G2YKxoG`，now 块十一图齐
- ✅ 分轮索引推到 109 / 七十三份
- ⬜ 主台账 41KB 无部分 patch 接口，R36–R110 均未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ `writing.html` 脚本生成、需 `gh` 登录：blocked（第三十轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 85 轮）
