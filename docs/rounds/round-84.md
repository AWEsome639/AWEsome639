# Round 84 · 把「十五页」铺开：index 与 404 先收平

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/uUrf5jzMAT" alt="十五片极薄透明竖板等距立在一条细基线上，靠右三片顶端各一点薄荷绿" width="880"></p>

<p align="center"><i>十五片薄板立在一条基线上，靠右三片顶端才刚点着——页面多了一片，导航和清单得跟上。</i></p>

## 改了什么

| 文件 | 推前 | 推后 | 改了什么 |
|---|---|---|---|
| `index.html` | 15652 | 15797 | 导航加 Now；页面列两处十四→十五；Map 卡英文一句；页尾 Elsewhere 加 Now；Latest 改写 |
| `404.html` | 6755 | 6956 | 导航加 Now；页面清单 14 → 15 行（Now 排在 Colophon 后）；两处十四页 → 十五页 |
| `docs/rounds/round-84.md` | — | 本文件 | 本轮记录 |

## 为什么先改这两页

上一轮开了 `now.html`，站点正文就从十四页变十五页。但「十四」这个数字不只在页面上，它同时存在于导航长度、清单行数、图与图注的句子、以及 head 里那句 description——数字一变，这四处都会谎。

先收 index 与 404：这两页是全站的入口与兜底，它们说错，人一点进来就错。

## 具体改在哪

**index.html**（六处）

1. 导航 `Colophon` 之后插一行 `<a href="now.html">Now</a>`，Now 定在 Colophon 之后、GitHub 之前——内部页连着排，外链统一靠后。
2. `Latest` 那一栏整段重写：从「第十四页站齐」改成「新开了一页 Now」，并指名分轮索引已补到第 83 行、本轮记录在 round-83。旧句里那两句历史（第 66 轮给 Colophon 入口、第 67 轮收平两处数字）已经在 round-66 / round-67 里写过，这里不必再占位置。
3. 页首那张七片薄片的图注：十四个页面 → 十五个页面，末尾的「Map、Repos 与 Colophon」改为「Map、Repos、Colophon 与 Now」。
4. Map 卡里那句 `Fourteen pages, one sentence each` → `Fifteen pages`。
5. 页尾那根基准线的图注：十四页 → 十五页。图片本身还是十四片（旧图不改），所以只改文字，不改 `alt`。
6. `Elsewhere` 一行链里，Colophon 后面接上 `Now · 此刻在做什么`。

**404.html**（四处）

1. `description` 里「十四页一句话一页」→ 十五页。这句是贴在搜索摘要上的，数字错了最难发现。
2. 导航 `Colophon` 之后插 `Now`，与 index 同位置。
3. 页面清单在 Colophon 行之后、隐私页行之前插一行 Now：四件正在做的事、最近三轮、还欠着的三条。
4. 清单里 Map 那行的说明「全站地图：十四页一句话一页」→ 十五页。

## 复核

- `index.html` 按 commit `012e37ba` 拉回：15797 字节，blob `4dad825d`，与本地构造稿 `diff` 零差异，与推送回执一致。
- `404.html` 按 commit `5d7b0be5` 拉回：6956 字节，blob `11cb5351`，同样零差异。
- 两个文件都是整篇内联重推（无局部 patch 接口），推前已在本地用 `assert s.count(old)==1` 逐条比对替换点，`diff` 只出现预期的六处与四处。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `uUrf5jzMAT` | 十五片极薄透明竖板等距立在一条细基线上，靠右三片顶端各一点薄荷绿 | 本文件页首配图 |

本地 `covers/` 已收。短链为 30 天签名票据，到期要换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `012e37ba` | index 收平十五页、导航接入 Now（15652 → 15797） |
| `5d7b0be5` | 404 收平十五页、清单补 Now 行（6755 → 6956） |

## 待办池快照

- ✅ index / 404 的十五页口径已收平
- ⬜ `map.html`（28266）仍写着十四页：它是「全站地图」，数字最不该错，下轮优先
- ⬜ `projects.html`（17080）与主页 `README.md`（17571，首排徽章 `Map-14 pages`）同属旧口径
- ⬜ 分轮索引第 82 行还写着「（15238 → 见本轮）」，第 83 行也未补
- ⬜ 主台账 41KB，无局部 patch 接口，拆分仍按原三步排
- ⬜ `writing.html` 由脚本生成，nav 无 Colophon、缺 twitter 三项：blocked（第八轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 63 轮）
