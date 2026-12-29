# Round 79 · 四篇 essay 的 head，补齐了一项

<p align="center"><img src="https://aka.doubaocdn.com/s/xDLO2nlWri" alt="三条细线从左侧不同高度斜向汇入右侧一根细轴，交汇处泛薄荷绿" width="880"></p>

日期：2026-12-30

## 改了什么

| 文件 | 推前 | 推后 | 改了什么 |
|---|---|---|---|
| `essay-harness.html` | 12989 | 13909 | 补 `twitter:title` / `twitter:description` / `twitter:image:alt` 三项；`og:description` 由一句加厚；「更稳的版本：三层，不是两层」节后落新图 `pWsZ4ZBFkb` |
| `sitemap.xml` | 6111 | 6563 | `essays.html` 补 `UiEVL94LMM` 的 `image:loc` 与 `lastmod` 推到 12-30；`essay-harness.html` 补 `pWsZ4ZBFkb` |

## 数出来的缺口

上轮把 `essays.html` 与 `404.html` 的 head 对完后，剩下的待办就是「四篇 essay 内页」。拉回四份稿子一数，四篇一模一样：`twitter:card` 与 `twitter:image` 都有，`twitter:title`、`twitter:description`、`twitter:image:alt` 三项全空。转发卡片上于是只有图，没有标题也没有一句话——跟 `essays.html` 上轮补的那个洞是同一类。

这轮先动 `essay-harness.html`：它是四篇里最长、也是 `og:description` 最薄的一篇（原句就一句「一次类比，以及它在哪里塌陷。」）。补完的三项与 `og:` 同名项对齐，描述改成把两个结论都点到的一句：解释得了通路意识、解释不了现象意识，也与可编辑性、身体与情绪回路相差很远。

## 三次重推

这篇 12989 字节的页子，整篇内联推了三次才对，两次都是「等长漂字」，`size` 一点看不出来：

1. 第一推（`e40776fb`）：手上打字时下意识把旧句里的六处「把」改成了「将」——`meta description` 一处、`lede` 一处、推论三条、想验证三件事里一条。字节数一样、size 也对，但这是动别人的旧字，违反「旧句原字不动」。拉回逐行 `diff` 才看出来。
2. 第二推（`61830bd2`）：把六处还原，却又在页脚把「公开仓」打成了「公开倉」，同样等长。
3. 第三推（`b220e3e1`）：改回「仓」，blob `8dbe3d72` 与本地稿一致。

`sitemap.xml` 也同样重推了一次：`colophon` 条目里的「薄荷绿」被敲成「薄蒿绿」，靠 `size` 6564 对 6563 看出。补回后 `c737ee24`，blob `9e281504`。

结论写进约定：**等长漂字只有拉回 `diff` 才看得见，`size` 只保得住字节数**；改旧页时，先把原字标出来，再动手。

## 复核

- 五份基准先核 blobs，均与台账一致：`essay-payoff` `efcb901a` 11193、`essay-harness` `4285b738` 12989、`essay-harness-cost` `aaf70e0b` 10963、`essay-gates` `97ebc42c` 10290、`sitemap` `4aef96f9` 6111。
- `essay-harness.html` 终稿按 commit `b220e3e1` 拉回：13909 字节，blob `8dbe3d72`，与本地 `git hash-object` 一致。
- `sitemap.xml` 终稿按 commit `c737ee24` 拉回：6563 字节，blob `9e281504`，与本地一致。
- 计数点：`essay-harness.html` 的 `twitter:` 项由二变五；`pWsZ4ZBFkb` 在该页只出现 1 次；`sitemap.xml` 的 `image:image` 块由 18 个变 20 个。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `pWsZ4ZBFkb` | 三圈极细的同心弧相互套叠，每圈各留一道缺口，缺口角度各不相同，最内圈缺口的内壁泛薄荷绿 | `essay-harness.html`「三层，不是两层」节后，图注写「自我模型不住在最里面，它是前两圈一直转着，转到某一道缝上才亮起来的那一点」 |
| `xDLO2nlWri` | 三条细长薄板从左侧不同高度斜向汇入右侧一根极细竖轴，交汇处一段泛薄荷绿 | 本文页首 |

本地 `covers/` 现 125 个文件（新增 `pWsZ4ZBFkb.png`、`xDLO2nlWri.png`）。短链是 30 天左右的签名票据，到期要替换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `e40776fb` | essay-harness 补三项元信息、加厚描述、落三层弧图（六处旧字误改） |
| `61830bd2` | 还原六处「把」（页脚又一个異体字） |
| `b220e3e1` | 页脚改回「仓」，blob 对到 8dbe3d72 |
| `138427b8` | sitemap 补 essays 与 harness 两张图 |
| `c737ee24` | sitemap 还原「荷」，blob 对到 9e281504 |

## 待办池快照

- ✅ `essays.html`、`404.html`、`essay-harness.html` 的 head 已逐页对齐
- ✅ sitemap 补上 `UiEVL94LMM` 与 `pWsZ4ZBFkb`
- ⬜ 剩下三篇 essay（payoff / harness-cost / gates）的 `twitter:` 三项尚未补齐
- ⬜ `writing.html`（29436，脚本生成）nav 无 Colophon、缺 twitter 三项：需改 `tools/build_writing_index.py` 且本机 `gh` 未登录，blocked（第四轮）
- ⬜ 主台账 R36–R79 未写入，图片底库仍写 83；归档仅到 R23，R24–R31 待移入
- ⬜ 私有仓 `cad2bim-final` 缺 description：无对应接口，blocked（连续 59 轮）
