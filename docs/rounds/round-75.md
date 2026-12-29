# Round 75 · 2026-12-30

## 这一轮做了什么

四页改动加一条下游同步，四篇 essay 内页里接上了三篇。

| # | 文件 | 变更 | 字节 | commit |
|---|---|---|---|---|
| 1 | `essay-payoff.html` | nav 补 Colophon；§四 末尾落新图 `dwmCu3bUlu` | 10771 → 11193 | `2c055764` |
| 2 | `essay-harness-cost.html` | nav 补 Colophon；§五 三个陷阱后落新图 `Zex2AME00i` | 10536 → 10963 | `caf4ff10` |
| 3 | `sitemap.xml` | 两页 `lastmod` 推到 2026-12-30，并各补一张 `image:loc` | 5286 → 5683 | `dde8fed4` |
| 4 | `essay-gates.html` | nav 补 Colophon | 10250 → 10290 | `ec9a5e84` |

四篇 essay 内页里只剩 001（`essay-harness.html`）还没接 Colophon，下一轮补。

## 为什么这么做

`essays.html` 与站点其余页都已将 Colophon 摆进 nav，只剩四篇 essay 内页还停在一日前的链接结构：一篇读完，下一页只能回 `essays.html` 或 `repos.html`，那一页的收尾写得再细也接不上。这轮先接三篇，理由很简单——两篇本来就要落图，一次改到位；第三篇字节最少，顺手一起过。

图的选择不从“好看”出发，从“这一节讲的是什么”出发：

- **004 第四节“曲线后面那段”**：`dwmCu3bUlu` 是一条长坡，前段几乎贴着水平往前爬，右侧忽然折起一小段。它对应的是“前半段陡、后半段平”的反转——后半段换到的不是高度，是斜率。
- **002 第五节“三个陷阱”**：`Zex2AME00i` 是三层同心的薄方框，最外层几乎不挡光，最内层才真挡。它对应“多层包装里没人能说清哪层在起作用”——上面那三枚旋钮，大多拧的是外两层。

两张图与各页原有封面在语义上错开，没有一张重复用两处。

## 怎么验的

沿用上一轮那套三步，一步不少：

1. 拉 `raw.githubusercontent.com/.../main/<path>?cb=$RANDOM` 存 `live-*`，`git hash-object` 对照台账：三份全部字节与 blob 无差。
2. Python 在 `live-*` 上做字符串替换生成 `new-*`，`len(s.encode())` 给出目标字节，`git hash-object` 现算 40 位 blob sha 做 `sha` 参数。
3. 推后按**新 commit sha** 回拉，与本地稿 `head -c -1` 后 `diff`：三次全部 `BYTE_SAME`（服务端吃掉末尾换行，11194→11193、10964→10963、5684→5683，差值恒为 1）。

## 补记：`essay-gates.html` 连重推两次

`essay-gates.html` 首推 `208e26bc` 时，我将原文第三节两处「把」写成了「将」（自述偏好只管新写文案，不动别人原句，这一条自己踩了）。字节数一样，光看 `size` 拔不出来；回拉 `diff` 才显形。

第一次修正 `cdb9569d` 只改回两处中的前一处，第二节括号里的「把随机、时间、网络全排除掉」又漂成「将」；第二次 `ec9a5e84` 才逐字节对齐，回拉得 `BYTE_SAME_GATES`。

教训落成一条可复用的做法：**任何“只是改 nav”的页，本地稿除那一行外必须与线上完全一致，推后用 `diff` 看差异行数，篇数应恒为 1（加末尾换行）。差异行数多于 1，就是自己动了不该动的地方。**

## 本轮生图清单

| 尾号 | 尺寸 | 用在哪 | 本地备份 |
|---|---|---|---|
| `dwmCu3bUlu` | 2048×1152 | `essay-payoff.html` §四 | `covers/dwmCu3bUlu.png`（2348115 字节）|
| `Zex2AME00i` | 2048×1152 | `essay-harness-cost.html` §五 | `covers/Zex2AME00i.png`（2437973 字节）|

统一语言未变：深炭蓝 `#0d0f12` 底、电蓝 `#3d6bff` 与薄荷绿 `#12d6c4` 细线、柔和体积光、大留白。图内无文字、字母、数字、logo、水印、签名、人物。两张均是外链热链，`covers/` 留本地副本。

## 待办池

- [ ] `essay-harness.html`（12644）nav 补 Colophon。
- [ ] `colophon.html` §04 台账表“第 36 轮起，现三十三份”改三十九份。
- [ ] `docs/rounds/README.md` 补第 75 行与份数四十分。
- [ ] 主台账 R36–R74 三十九轮的合并稿（单独占一轮）。
- [ ] `map.html` footer 七链里补 colophon 链。
- [ ] 主仓 `README.md` 首排 `Map-13 pages` 徽章改十四页；“每一小时”节写“每小时”改十五分钟。
- [ ] 私有仓 `cad2bim-final` 补 description —— **blocked**（MCP 无对应接口，连续 55+ 轮）。

## 约束回扣

事实红线一处未动：355 款 / 420 个 `.ets` / 12 语言 / v2.0.1 / v2.1.0 目标 394 款·18 语言·143 成就 / 84 项报名 / 18 项名次 / 最好前 3.7% / 121 张认证 / 66 篇写作 / Zindi 第 7·190 与前 10·469。本轮只改 nav 行、图注、`lastmod` 与 `image:loc`。

外链声明：全部图片为 `aka.doubaocdn.com` 短链热链，属 30 天签名票据，到期需逐个替换；`covers/` 里留着本地副本，换链时不必重新生图。
