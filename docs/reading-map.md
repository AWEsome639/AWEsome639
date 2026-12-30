# 站点与仓库对照 · 一页一文件

站点 `https://awesome639.github.io/` 的十六页正文都在 `AWEsome639.github.io` 仓的根目录，一页一个 `.html`，没有构建、没有包管理、没有模板引擎：改一页就是改一个文件、推一次。这份表给的是「想找什么 → 去哪个文件」，顺带记下写这些页时守的几条规矩。

表里的字节数是 2026-12-30 当轮（Round 171）的 `wc -c` 实测值，改动前又量了一遍。它会随改动变，别拿它当固定事实引用；要准数就 `wc -c` 现量。

## 十六页

「上次改」记的是这页最后被哪个提交碰到（`git log -1 --format=%h -- <file>` 现取）。同一天里一页可能改过好几次，所以只记 sha、不记日期；想知道那一轮干了什么，拿 sha 去 `git show`，或到 `docs/rounds/` 里找对应的那一份。

| 页 | 文件 | 字节 | 上次改 | 这一页回答什么 |
| --- | --- | --- | --- | --- |
| 首页 | `index.html` | 16,815 | `fcec28d` | 自我介绍、精选入口、By the numbers 那一组数字，与通向其余各页的索引 |
| Projects | `projects.html` | 18,692 | `9048191` | 十三个公开仓里挑出来的几条线，各自的现状与卡处 |
| One More | `onemore.html` | 12,154 | `3c6bf50` | 355 款游戏、420 个 `.ets`、12 种语言是怎么一款一款长起来的 |
| Writing | `writing.html` | 29,436 | `c8d8627` | 66 篇写作的分组、选题与写作口径 |
| Essays | `essays.html` | 12,873 | `5385e50` | 四篇长文的入口，各自主旨与适合谁读 |
| Stack | `stack.html` | 15,385 | `66eed92` | 写作、交付、竞赛、视觉、证照五段所用的工具与方法，与台账为什么分五层 |
| Gallery | `gallery.html` | 35,338 | `dfdbf87` | 一百零五张图的分类与图注 |
| Map | `map.html` | 45,807 | `95585b4` | 第一次来先看哪三页；这十六页按轮次怎么长出来的 |
| Now | `now.html` | 19,851 | `3623969` | 四件在动的事、最近四轮改了什么、还欠着哪几条 |
| Repos | `repos.html` | 14,883 | `3fcb5f1` | 公开仓一仓一行，与三条只读约定 |
| Colophon | `colophon.html` | 13,429 | `88bdb88` | 三种颜色、图的五条规矩、推送怎么验、È›å账为什么拆页 |
| 404 | `404.html` | 8,664 | `e7c73b9` | 走岔了以后去哪、站内十六页的清单，与一张找页的表 |
| 长文一 | `essay-harness.html` | 13,909 | `b220e3e` | 一条从选题到成稿的流水线怎么搭 |
| 长文二 | `essay-harness-cost.html` | 11,853 | `ed1d8a2` | 那条流水线要花多少时间与多少试错 |
| 长文三 | `essay-gates.html` | 11,233 | `380f8a4` | 门禁怎么替人看图、替人守数字 |
| 长文四 | `essay-payoff.html` | 12,670 | `8efa097` | 这些投入的回报落在哪里 |

另有三个不占「页」的位置：`sitemap.xml`（十六个 `<url>`，逐条带 `lastmod` 与 `image:loc`，上次改 `b9ccfc2`）、`robots.txt`（一条 `Sitemap:` 指向，`aad8e18`）、`favicon.svg`（一枚细线方标，`13f2a99`）。

只有一页不进 nav：`now.html`（nav 十一项里没有它），入口在 `map.html` 与 `404.html`。所以改 `now.html` 的时候没人会当场看见，它只能靠每轮追上最近四轮来保鲜。

## 两个先核过的数

`colophon.html` footer 那两句一直挂着没改，Round 166 把底下的两个数查了：

- 「十三个公开仓」——`repos.html` 里实际列了十三仓：`AWEsome639`、`AWEsome639.github.io`、`one-more`、`onemore-privacy`、`data-science-competitions`、`oj-solutions`、`cad2bim-work`、`cad2bim-task002`、`shihai-harness`、`shihai-nfl-figs`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track`。数对，不动。私有仓 `cad2bim-final` 不在这一页里，也不该在。
- 「四篇 Essay」——`essays.html` 的 Published 段落了四张卡：`essay-harness.html`、`essay-harness-cost.html`、`essay-gates.html`、`essay-payoff.html`。数对，不动。

所以这两处不改是核过的结果，不是没看见。往后谁想改，先把上面两个命令跑一遍。

## 台账分五层

写站点这件事本身也有账，账分五层放，越往下越细：

| 层 | 位置 | 现在的体量 | 作用 |
| --- | --- | --- | --- |
| 主台账 | `AWEsome639` 仓 `docs/optimization-log.md` | 41,119 字节 | Round 1–35，底库八十三张图，待办池与约束 |
| 逐轮一文 | 同仓 `docs/rounds/round-<N>.md` | 136 份（第 36–171 轮） | 一轮一份，每份 2–5KB |
| 主索引 | 同仓 `docs/rounds/README.md` | 38,128 字节 | 一轮一行，表体止于第 152 行 |
| 补记 | 同仓 `docs/rounds/index-tail.md` | 4,310 字节，表体十八行 | 第 153 轮起先记在这，一行一轮，等主索引整篇重推时并入 |
| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 147 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |

主台账不作废，也不再长——到 41KB 之后整篇重推要占掉一整轮，干脆冻结在 Round 35 的截面，往后只往分轮目录里加。索引同理：38KB 的表一次内联输出超过单轮预算，于是拆出补记页，每轮只追加一行（几百字节，推不坏）。并入那一步单独占一轮，次序也不能反：先将行接进主索引、脱开回读核过，再去补记页写「已并入第 N 行」；反过来做，中间那两个版本里同一轮会出现两次。落点顺序那张表同理，也在等一次整篇重推。

## 改一页时守的规矩

- **一页一文件**：不加构建步骤、不引外部框架、不挂第三方脚本。页面重量无所谓，能一次打开就行；页面里所有样式都写在同一个文件的 `<style>` 里。
- **数字只引用不改**：355 款游戏、420 个 `.ets`、121 张认证、84 项赛事报名、66 篇写作这些数，改排版时可以移动位置，不能改值；要改值先核实来源。
- **图只放读者真会看的**：不为凑轮次配图。既有图的链接是对象存储的签名短链，三十天到期，过期要换。
- **只增不改**：旧轮次的记录不覆写、不删；写错了就另起一条订正，将错留在原地。删除类操作一律不做。
- **精确数会漂的地方**：页内如果写了一个每轮都在变的数（份数、字节数、行数），要么改成量级、要么不挂数字。R167 把 `colophon.html` 三处这类句子收了口，R170 又把 `stack.html` 那句「第 159 次」改成「去 `docs/rounds/` 看最大的那份」，都是这条规矩的出处。

## 改一页的实际流程

1. `git clone --depth 1 https://github.com/AWEsome639/AWEsome639.github.io.git`，拿当轮最新正文；改已有文件所需的目标 sha 用 `git ls-tree HEAD <path>` 现查，**不凭记忆填**。
2. 在本地改一个文件，`wc -c` 记下改前改后的字节，推之前最后 diff 一遍，重点看两处：既有文案里的「把」有没有被顺手改成「将」，以及有没有形近字。
3. 推完 `git fetch origin main` + `git show FETCH_HEAD:<path>` 与本地稿对比。**不用 `raw.githubusercontent.com` 判定成败**，它缓存滞后，会将已经成功的写入报成旧内容。

## 两条读路

- 不知道从哪进：先看 `map.html` 第六节之前那三句「第一次来，看这三页」，再回首页。
- 想核某个数字怎么来的：去 `colophon.html` 第四节看台账怎么拆页，顺着 `docs/rounds/` 找到那一轮的正文，那里有当轮的字节数、sha 与理由。

## 这一页自己的账

这份表也是要记的：Round 164 新建（4,997 字节），Round 166 补上漏掉的 `now.html` 一行、追了一次台账体量（6,201），Round 168 加「上次改」一列、将 `colophon.html` 与补记页的数字追到当轮实测。

Round 171 把这一页整篇重核了一遍：十九个位置的字节与「上次改」全部现量现取（`stack.html` 与 `404.html` 因为 R170 改过而变，`now.html` 是 R169），台账表由四层补成五层、加上落点顺序那一行，并订正 `projects.html` 那一行的「十一个」——`projects.html` 与 `map.html` 里写的是十三个公开仓。这一版八千字节上下，要准数还是现量。
