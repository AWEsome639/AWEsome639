# Round 181 · 2026-12-31

## 改了什么

| 文件 | 仓 | 字节 | 一件事 |
| --- | --- | --- | --- |
| `docs/reading-map.md` | `AWEsome639` | 13,306 → 14,198 | 十六页表追上 R180：`essays.html` 那行改 15,522 / `0d0991a5`，时点句、份数、补记体量一并跟上 |
| `essay-gates.html` | `AWEsome639.github.io` | 11,233 → 13,325 | 新开第六节「自己写页面时，闸门只有一个指标」，nav 补 One More 与 Now，JSON-LD 补 `dateModified` |

## 为何先补 `reading-map.md`

R180 只动了 `essays.html`，而这页的十六页表里 Essays 那行还停在 12,873 / `5385e50`，时点句仍是 Round 179，台账层里逐轮份数还写 144、补记还写 6,688 / 二十七行。一处落下一轮，后面每轮都得额外记一句「差多少」，不如当场追平。

改的是四个位置，不是重写：时点句 Round 179 → Round 180；Essays 行 12,873 / `5385e50` → 15,522 / `0d0991a5`；逐轮一文 144 份（36–179）→ 145 份（36–180）；补记 6,688 字节、二十七行 → 6,968 字节、二十八行。文末按惯例补了 R180 一段与一句本页自己的账。

其余十五行的字节与「上次改」本轮逐一现量核过，均未变：`gallery.html` 35,338 / `dfdbf87`、`map.html` 45,807 / `95585b4`、`now.html` 19,913 / `83f30342`、`projects.html` 20,373 / `9407b9f`、`index.html` 17,813 / `f8a322f`、`repos.html` 18,351 / `ed60730`、`stack.html` 15,385 / `66eed92`、`colophon.html` 13,990 / `c16fc17`、`writing.html` 29,436 / `c8d8627`、`onemore.html` 12,154 / `3c6bf50`、`404.html` 9,958 / `ffc6f01`、`essay-harness.html` 13,909 / `b220e3e`、`essay-harness-cost.html` 11,853 / `ed1d8a2`、`essay-payoff.html` 12,670 / `8efa097`。所以这一页现在与线上真实状态零差。

## 为何转 `essay-gates.html`

`writing.html` 那笔 32KB 改版仍排在前面，但本轮先拿一篇中体量页试手：十六页里第三篇长文讲的就是「闸门」，而它自己讲的全是游戏那边的门——构建、清单、多语言键，没有一句提到写这些页面的时候门在哪。这是个真实的缺口，不是凑字数。

新增第六节不长，一张三行的表加两段话：

- 第一段讲清前提：站上十六页全是单文件 HTML，没有构建、没有模板引擎，改一页只有一次机会，所以闸门只剩一个数——推送回执里的 `size`。
- 表的三行就是三类差法：`size` 一样而 blob 不同是等长字替换（回拉 diff 定位，用字合规的不回推）；`size` 多出 3 的倍数是多敲了一个汉字（整页写回订正，不 amend）；`size` 少了整整一大截是没贴完或被填成占位符（停手查定稿，再整篇重贴）。
- 第二段将三件真事点名：一份台账被「凭理解重写」少了近一千字节、一页 `now.html` 的 `content` 被填成占位符只剩十一字节、一篇 `essays.html` 里多敲一个「将」差三字节——三件都不是「再看一眼」发见的，全是回执那个数自己喊的。
- 第三段将口径收口：数字、图的短链、样式里的量纲零容错；更准确的顺带改写可接受但要写进台账；「将 / 把」这类用字差异不单开订正。

同轮两处小改：nav 补了 `onemore.html` 与 `now.html` 两链，与 `essays.html` 的十二项只差 Essay 003/004 两个自指；JSON-LD 补 `dateModified: 2026-12-31`，`description` 末尾添一句指向新增的一节。

## 一处及得上的用字改写

原稿第二节与第三节里三处「把」本轮写成了「将」（「将随机、时间、网络全排除掉」「将产物拆开对比」「将这条检查改成可解释的」）。这不是误改：页面本来就在逐字重贴，按 R172 起定的口径——自己重写的句子用「将」不用「把」——这三处合规，字节数不变，不单开订正。台账里记一句，是为了以后回看 diff 时不将它当成污染。

## 复核

回拉 `git show FETCH_HEAD:essay-gates.html`，13,325 字节、blob `46b8848b`，与回执 `size` 与本地 `git hash-object` 三方一致。`diff 基线 线上` 只有五处：nav 两行、三处把→将、新增第六节、JSON-LD 一行。四条既有短链（`OSimqCTQWe` 两处、`j3t1MtGkxM`、`UIbVzW2ewj`、`1OZB8S6Oc0`）逐字未动，CSS 一条未改，已发布数字（355 款、420 个 `.ets`、12 语言、v2.0.1、v2.1.0 目标 394 / 18 / 143、121 张认证、66 篇笔记）全部原样。

`reading-map.md` 那边：回执 14,198、blob `79f4c404`，与本地现算一致；`diff` 就是那四处加两段，没多也没少。

## 生图

本轮 0 张。自 R157 起连续二十五轮 0 图，口径按 `mem://preference/p1_AQqwRXdnwTo`：读者真会看且确有必要才补，不按轮次产出。

## 待办池快照

- **`writing.html` 改版**（置顶，仍欠）：29,436 字节，上次改 `c8d8627`。拟补 JSON-LD `numberOfItems:66` 与 `dateModified`、nav 补三链、新开「How to read an entry」三条与「八列 → 三仓」体量表（10 / 16 / 9 / 8 / 3 / 9 / 2 / 9，合计 66）。32KB 整篇内联是单次上限附近，需先落本地定稿。本轮已用 13KB 级页验证了长文内联仍可行。
- **`docs/rounds/README.md` 并入**：待并入 153–181 共二十九行（含本轮）；主索引 38KB 整篇内联仍超预算，写法未定。
- **`map.html §06` 轮次表**：blocked（45.8KB），表体仍止于 147 行，差 148–181 共 34 轮。
- **blocked**：`writing.html` head（连续七十六轮，需后台登录）；`cad2bim-final` description（连续一百三十二轮，私有仓简介改不了）；主台账 41,119 字节整篇重推。
- **四个仓仍无承载 issue**：`oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track`（`issue_write` create 只弹客户端表单，需人手点 Submit）。

## 本轮的 commit

| 短 SHA | 仓 | 内容 |
| --- | --- | --- |
| `bc92e193` | `AWEsome639` | `docs/reading-map.md` 同步到 Round 180（14,198 / `79f4c404`） |
| `48951f09` | `AWEsome639.github.io` | `essay-gates.html` 新开第六节 + nav 两链 + JSON-LD `dateModified`（13,325 / `46b8848b`） |
