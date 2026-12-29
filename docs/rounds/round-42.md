# Round 42 — Writing 的 01、03 两节补上图，图库收第 41 轮两张到 95

日期：2026-12-29 · 账号：AWEsome639 · 本轮 7 个 commit

---

## 一、改了什么

| 文件 | 仓 | 变更 |
|---|---|---|
| `gallery.html` | AWEsome639.github.io | 28497 → 29206。建 **Round 41** 分组（`5CuQK2gdsL`、`45VGAoIrMg`），计数 93 → 95；`<span id="cnt">` 与封面图注「九十三张」→「九十五张」 |
| `writing.html` | AWEsome639.github.io | 27214 → 28120。§01 Foundations 与 §03 交付总览之后各插一张 `figure.inline`（`C77gmrNzJt`、`KJ2okNwsfv`），八节里现在 01/03/04/06/07 有图 + 索引卡 + hero + strip |
| `essays.html` | AWEsome639.github.io | 8323 → 8523。首屏 banner（`ypcIrUoDYu`）补上 `figcaption`，与 Queue 那张（`rLg9rXrNUJ`）写法统一；顺手把两处「把」改成「将」 |
| `README.md` | AWEsome639 | 17005 → 17008。图库计数「93 张」→「95 张」；三处「把」改「将」（整篇重推） |
| `index.html` | AWEsome639.github.io | 13791 → 13754。`.latest` 重写：Writing 01/03 配图、图库 95、round-42 指针 |
| `docs/rounds/round-42.md` | AWEsome639 | 新建（本文件） |
| `docs/rounds/README.md` | AWEsome639 | 4585 字节。分轮表加第 42 行；合并计划末句改为 R42 快照（底库 95、待办池换 R42） |

---

## 二、为什么

1. **图库与计数先还债。** Round 41 两张图只落进了 map，图库还停在 93。这轮先建 Round 41 分组、把四处计数一次推到 95，不再拖。
2. **Writing 是全站图密度最低的一页。** 八节里 04/06/07 有图、02 与 05、08 没有，开头两节（01 与 03）也一直空着。挑 01（十篇长文）与 03（交付总览）补图——这两节是整页的“入口”，而后面的 02 本身条目最多、已经很长，再加图只会把阅读节奏切断。
3. **essays 的那张 banner 一直没图注。** 同一个页面上 Queue 那张有图注、首屏那张没有，是明显的写法不一致；这是小改，但一整页只改一行也得整篇重推，所以与上面几个改动捆在同一轮。
4. **两处「把」→「将」是口径统一。** 奥森的用字偏好是「和」与「将」；遇到顺手改的地方就改，但不为此单独开一轮——文字口径不值得占一次 commit。

---

## 三、复核

- 六个改动文件都从 `main` 拉回基准后再改，`diff -q` 零差异；blob `sha` 全部现算（`git hash-object`）：gallery `c8f1e702…`、index `4d5cc946…`、writing `ab8383f5…`、essays `015608c4…`、README `a5e67f3d…`、rounds-README `d7bd8b8f…`。
- 推后按**新 commit sha** 钉 raw 逐字节 `diff`，六份全零差异；`gallery.html` 的 `figure img` 计数等于 95、与页上 `cnt` 一致；`writing.html` 的 `figure` 由 6 变 8。
- 四份页面跑 `HTMLParser`：`err 0` / `unclosed 0`。

---

## 四、生图清单（本轮 2 张）

| 短链尾号 | 构图 | 落在哪 |
|---|---|---|
| `C77gmrNzJt` | 两块极薄方板前后错位悬空，前板刻满细密电蓝短刻线、后板只有一道细长线，错位缝隙透薄荷绿，左上斜落体积光 | `writing.html` §01，同时收进 gallery Round 42（下轮） |
| `KJ2okNwsfv` | 两片极薄方板以窄 V 字对开，缝里一线薄荷绿，两板外侧各两三道极细同心弧，左下斜落体积光 | `writing.html` §03，同时收进 gallery Round 42 |

两张均 2048×1152 PNG，无文字、无字母、无数字、无 logo、无签名、无真人肖像。本地已备份到 `covers/`（现 95 个文件）。**外链为 30 天签名票据，到期需替换。**

避开了已有构图：§01 没有再用“一排立在一条线上”（已有多张）、也没用“导轨+薄片”（map §06 已有）；§03 没有再用“阶梃”“轴+刻线”“梁+垂片”，改用 V 字对开加同心弧。

---

## 五、未做与原因

- **writing 的 02/05/08 仍无内嵌图**：02 有 16 条、正文已很长，再加图只会打断阅读；05 只有 3 条、不值得占一张图；08 已紧跟页尾 strip。
- **`map.html` §05 页面清单仍 11 行**：拆成 15 行会连带改 §01 的“十三页”口径，单占一轮做。
- **主台账 `docs/optimization-log.md` 仍未合并**：R36–R42 七轮未写入，底库仍 83、实际 95。
- **各仓 README 徽章色板未统一**：仍散在 5 个仓。

---

## 六、commit

| 顺序 | 短 SHA | 文件 | 字节 |
|---|---|---|---|
| 1 | `11344c13` | `gallery.html` | 28497 → 29206 |
| 2 | `1e367040` | `index.html` | 13791 → 13754 |
| 3 | `d6715d60` | `writing.html` | 27214 → 28120 |
| 4 | `06d04ecd` | `essays.html` | 8323 → 8523 |
| 5 | `98f6862b` | `README.md` | 17005 → 17008 |
| 6 | 本文件 | `docs/rounds/round-42.md` | 新建 |
| 7 | 待推 | `docs/rounds/README.md` | 4585 → 待定 |

---

## 七、待办池（从高到低）

1. gallery 建 Round 42 分组（`C77gmrNzJt`、`KJ2okNwsfv`）到 97，四处计数再齐。
2. 主台账合并：移 R24–R31 进归档 → 主台账只留 R32 起 → 再并 round-36…42 七节，底库一次补到 97，待办池换成本节快照。
3. `map.html` §05 页面清单拆成 15 行（四篇 essay 各占一行），§01 的“十三页”口径跟着改。
4. 各业务仓 README 徽章色板统一到 shields.io flat-square `2C5BFF` / `12D6C4`。
5. `writing.html` §05（3 条）可考虑一张小图；§02 维持纯文字。
6. 私有仓 `cad2bim-final` 缺 description —— MCP 无此接口，**blocked × 38 轮**。

---

## 八、本轮新增的一条约束

**同一页的图只能往前排。** writing.html 做图的顺序是从 01 往后推，不从 08 往前补：靠前的节是入口，已经用掉的图要留给还没图的靠后节，不能因为后面好写就把入口空着。
