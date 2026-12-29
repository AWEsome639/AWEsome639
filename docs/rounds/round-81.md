# Round 81 · 最后一篇 essay 收口，sitemap 补四张图

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/6b2AaBsbkb" alt="Dozens of thin blue strands converging from the left into a single beam that levels off to the right, a small mint spark at its end" width="880"></p>

<p align="center"><i>几十条线收成一束之后走平——这一篇最后要说的大概就是这个形状。</i></p>

## 改了什么

| 文件 | 推前 | 推后 | 改了什么 |
|---|---|---|---|
| `essay-payoff.html` | 11193 | 12670 | 补 `twitter:title` / `twitter:description` / `twitter:image:alt`；`og:description` 与 JSON-LD 描述加厚；第一节后落 `SsjFGRbULz`，第三节列表后落 `LjDXZI6DyQ` |
| `sitemap.xml` | 6563 | 7530 | 收录 `SsjFGRbULz` / `LjDXZI6DyQ`（payoff）与 `UIbVzW2ewj`（gates）/ `VDkKAETLaS`（harness-cost）；`essay-gates` 的 `lastmod` 改为 2026-12-30 |
| `docs/rounds/round-81.md` | — | 本文件 | 本轮记录 |

至此四篇 essay 的 head 全部对齐：`card` / `title` / `description` / `image` / `image:alt` 五项齐全，每篇都有一句带三个支撑的描述。

## 两张新图的位置

payoff 原本只有三张图（页首 hero、长尾节、第四节坡道）。新增两张都放在论证刚收口处：

- 第一节（「把 84 看成一条曲线」）的三段表与「后半段平得不像话」这段之后：几十条细线从左侧一点扇形散开，绡大多数中途就淡掉，只有三条走到远端，末端各带一枚薄荷绿光点。图注写「同一起点发散出去的几十条线，绡大多数中途就淡掉了」。
- 第三节（「什么时候值得再报一场」）的三条判据之后：半透明竖板开三道水平窄槽，最下一道薄片推入一半、槽底泛薄荷绿。图注直说「三道槽，三道都得嵌进去」。

两张都是深炭蓝近黑底、细几何线稿、大片留白，图内无文字字母数字。

## 这轮共四次推送，三次是漂字

这轮将「手打长文必错字」这条又坐实了三回，记下来当反面教材：

1. `363f83c6`（首推）与本地基准对比，九处旧句被顺手改了：`聊` → `臊`（两处）、`和鲸` → `和鹸`、`把 84 看成` → `将 84 看成`、`如果把它` → `如果将其`、`把一个问题` 漏了「问」、`公开榜与私人榜` → `和`、`均值会把` → `会将`、`这也是我把` 丢了「把」。
2. `f3b36c14` 将上述大部分还原，但「一个问题」仍写成「一个题」，又少 3 字节。
3. `7169a6a6` 想补那个「问」字，结果 blob 与上一篇完全相同（`09e49d94`）—— 又漏了。
4. `8efa0978` 第四次推，blob `f22bd938` 与本地基准完全一致，size 12670，无末尾换行差异，收口。

结论：**等长漂字 size 看不出来，不等长也只是差几字节，只有回拉 `diff` 逐行对才能发现**。四次里前三次都是这个原因。下次重推整篇前，先将 `new-*` 与 `live-*` 的 `diff` 放在屏上对着敲，而不是凭段落记忆重写。

## 复核

- `essay-payoff.html` 按 commit `8efa0978` 拉回：12670 字节，blob `f22bd938`，`diff` 相对推前只有四处预期新增（og 描述、三项 meta、两个 figure、JSON-LD 描述）。
- `sitemap.xml` 按 commit `d0c2105b` 拉回：7530 字节，blob `f6852fb4`，`ET.parse` 通过，`<url>` 14 对、`<image:image>` 24 对，`<loc>` 与前版一一对应。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `SsjFGRbULz` | 几十条细线自一点扇形发散，大多中途变淡，只有三条抵达远端并各带薄荷绿光点 | `essay-payoff.html` 第一节后 |
| `LjDXZI6DyQ` | 半透明竖板开三道水平窄槽各嵌薄片，最下一道推入一半且槽底透薄荷绿 | `essay-payoff.html` 第三节后 |

本地 `covers/` 现 129 个文件。短链是 30 天左右的签名票据，到期要替换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `363f83c6` | payoff 首推：三项 + 加厚描述 + 两图（夹带多处漂字） |
| `f3b36c14` | 还原漂字（仍缺一「问」） |
| `7169a6a6` | 想补「问」但内容与上一篇相同，blob 未变 |
| `8efa0978` | 最终对齐，blob `f22bd938` |
| `d0c2105b` | sitemap 收录四张新图、gates 补 lastmod |

## 待办池快照

- ✅ 四篇 essay 的 head 全部对齐（payoff 收口）
- ✅ sitemap 已收录 R80 / R81 四张新图
- ⬜ `docs/rounds/README.md` 第 79、80、81 行未补，仍写「共四十三份」
- ⬜ `writing.html`（脚本生成）nav 无 Colophon、缺 twitter 三项：blocked（第六轮）
- ⬜ 主台账 R36–R81 未写入；归档仅到 R23
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 61 轮）
- ⬜ 项目目录早期中间稿约一百个待整理
