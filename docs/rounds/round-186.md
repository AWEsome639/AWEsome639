# Round 186 · 四篇 Essay 的互指在收尾

日期：2026-12-31　时点：Round 186　本轮 2 笔站点仓 commit、0 张新图

## 改了什么

| 文件 | 字节 | commit | 一句话 |
| --- | --- | --- | --- |
| `essay-gates.html` | 13,325 → 13,949 | `fbe1b39` | nav 补 Essay 004（十五项）；页尾新开一句点名 001/002/004 各答什么；JSON-LD 补 `isPartOf` 系列声明 |
| `essay-payoff.html` | 14,370 → 14,907 | `1dd456b` | nav 补 One More、Colophon 与 Now 换到同序（十五项）；页尾点名 001/002/003；JSON-LD 补 `isPartOf`；全页六处「把」落成「将」 |

## 为什么做这件

R185 待办池首项写的就是这两页：「`essay-gates.html` 缺 Essay 004、`essay-payoff.html` 缺 One More 的 nav 收尾」。开工前逐页点数，两处都属实，另有一处 R185 没写进去的小毛病：`essay-payoff` 的 `Repos → Now → Colophon` 与其余三页的 `Repos → Colophon → Now` 不一致，本轮一并换位。

补完之后，四篇的 nav 项数：001 十六项（含 GitHub 与 Issue #1 两个出口）、002/003/004 各十五项。四个页面现在都能走到另外三篇，读者从任意一篇进去都不再断在半路。这里刻意不加「自指链接」：004 的 nav 不挂 004，003 的 nav 不挂 003——掉了这个亦不影响到达，但会让 nav 长度随页码漂移。

页尾那句不只是把标题抄一遍，各篇点的是它能回答的问题：001 拆类比的边界，002 算这条产线一个月的账，003 讲没有名次可依时靠什么判断东西还是好的，004 回到投入侧把 84 与 18 画成一条曲线。四句拼起来，一组的题眼才立得住。

`isPartOf` 是这一轮唯一的结构性新增：四篇原来只有各自的 `BlogPosting`，谁也认不出自己属于哪个系列；现在 003 与 004 先挂上 `CreativeWorkSeries`（名「一个人的产品线与它的账」，指回 `essays.html`）。001 与 002 的同一字段下一轮补，本轮不做四页齐推。

## 核过什么

- 两页既有短链逐个比对，计数未变：003 为 `OSimqCTQWe`×4、`j3t1MtGkxM`、`UIbVzW2ewj`、`1OZB8S6Oc0`；004 为 `RBWs9omT8i`×4、`SsjFGRbULz`、`KVwhtNDXdR`、`LjDXZI6DyQ`、`dwmCu3bUlu`（外链为 30 天签名票据，到期需替换）。
- 已发布数字零改动：003 的 355 款 / 420 个 `.ets` / 12 语言 / 121 张认证 / 66 篇笔记、004 的 84 项报名（72 · 6 · 1 · 3 · 1 · 1）与 18 个名次（7 / 190、10 / 469、前 3.7%、0.8084、0.7743）全部原样。
- `<title>`、OG、twitter 三处元信息一字未动；两页 `datePublished` 仍是 2026-12-28，`dateModified` 仍是 2026-12-31（同日，无需改）。
- 回执 `size` 与本地字节相等（13,949 / 14,907），回拉 `git hash-object` 与服务端 blob 相等（`3f964d16` / `65be61be`），`diff` 零行差。

## 事故与订正（都发生在推送前）

1. **004 的 nav 第一稿插成了自指**：我在 Essay 003 后面顺手加了 `<a href="essay-payoff.html">Essay 004</a>`，等于让 004 指向自己，且多出 46 字节。推送前 diff 一眼看见，推翻重做。
2. **003 的系列句初稿带两个「把」**：该页原本只有 2 个「把」，且都在讲「'把'被改成'将'」那段引文里；我的新句让计数变 4。改成「将」后回到 2，即引文里的那两个。
3. **004 全页 6 处「把」→「将」**：属 R172 起视为合规的等长改写，不单开订正；004 由此全页零「把」，与 001/002 同向。等长替换在 `size` 上看不出来，靠逐页 diff 确认。

## 待办池

1. `docs/reading-map.md`（18,239，`8546f3ba`）时点仍停在 Round 184；R185、R186 四页的新字节与新 blob、逐轮「150 份」与补记页 8,906/三十三行都还没写进去。
2. 001 与 002 的 JSON-LD 缺 `isPartOf`，下一轮补齐，四页系列声明才算齐。
3. `writing.html` 29,436 改版：nav 补 One More / Colophon / Now、JSON-LD 补 `numberOfItems:66` 与 `dateModified`、新开「How to read an entry」。32KB 级单次内联从未验证，拆两步先做头部与 JSON-LD。
4. 主索引 `docs/rounds/README.md`（38,128）表体止于 152 行、份数句仍「一百一十七」；153–186 现全在补记页。整篇内联判超预算，blocked 第 39 轮。
5. `map.html §06` 轮次表停在 147 行，差 148–186 共 39 轮；45.8KB 超单次内联预算，blocked 第 39 轮。
6. `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue；`issue_write` create 只弹客户端表单，需在客户端点 Submit。
7. `writing.html` 头部仍需 `gh` 后台登录，blocked 连续八十一轮。
8. 私有仓 `cad2bim-final` 缺 description，blocked 连续一百三十七轮。

## 本轮 commit

| # | commit | 仓 | 内容 |
| --- | --- | --- | --- |
| 1 | `fbe1b39` | `AWEsome639.github.io` | `essay-gates.html` nav 补 Essay 004、页尾点名另三篇、JSON-LD 补 `isPartOf` |
| 2 | `1dd456b` | `AWEsome639.github.io` | `essay-payoff.html` nav 补 One More、Colophon/Now 换位、页尾点名另三篇、JSON-LD 补 `isPartOf` |

## 生图清单

本轮新增 0 张，连续三十轮 0 张。图片额度按用户 2026-12-30 的明确要求停用（`mem://preference/p1_AQqwRXdnwTo`），升级改走文本、结构、索引与元信息；既有页面上的 CDN 短链只读不动。
