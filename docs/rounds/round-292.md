# Round 292 · 2027-01-01

## 改了什么

四笔数据落在两仓，前后各有一支 runner 与一份载荷。索引两页接第 291 行，站点三页跟着走，四份台账分两支收口到 362,168，末了建档。

- 索引两页：`docs/rounds/index-tail.md` 78,230 → **80,091**，新增第 291 行，表后又添一节「号与字节的取法」，讲字节从哪量、七位号与 blob 哈希为何不是一回事；主索引 `docs/rounds/README.md` 100,397 → **101,098**，份数句推到 Round 291 / 二百五十六份，表体接上 `| 291 |`，份数段尾巴补一句说明补记页已有的两节（`35e552b`）。
- 站点三页：`map.html` 76,166 → **76,659**（§06 接第 291 行、表后句改到 291 并注「第 291 行是 Round 292 补的」）、`now.html` 21,694 → **21,767**（四卡换 288–291、台账句到 `round-291.md` / 二百五十六份 / 一百四十二行 / 八万零九十一字节 / 第 291 行），两页同一笔 `e10077f`；`index.html` 25,668 → **26,084**（`Latest` 末段补 R291 一笔、份数到 256、末句改指 `round-291`，`c9b113d`）。
- 四份台账：`docs/publish-checks.md` 25,948 → **27,069** 与 `docs/shortlink-inventory.md` 25,126 → **25,830** 同一笔（`5ddd38c`）；`docs/reading-map.md` 65,012 → **65,779** 与 `docs/site-nav-audit.md` 20,308 → **20,719** 另一笔（`741a6a0`）。十六页合计由 361,186 改到 **362,168**（+493 +73 +416）。
- 这一份建档 4,741 字节。

## 次序第十四遍的理由

依赖还是那条链：台账要写站点三页的新字节与新号，站点三页要写索引两页的新字节与份数（`now.html` 那句还挂着补记页的行数与字节），索引两页又要先落库才知道自己的号。四笔仍占满一轮。

变的是推法。上一轮站点三页拆三支、四份台账拆两支，一轮插不进第七支；这一轮改成「载荷 + runner」两层：载荷只写 ops 与 EXPECT，存到 `docs/ci/` 下（不在 `.github/workflows/`，因此不会自触发）；runner 九百字节，读回载荷、剥十格、`exec`，再 commit 与 push。站点两页一支、首页一支、台账两支，四支 runner 各自落一笔，且 runner 体积小到能一眼看完。

## 两处手感

**一、绿灯不等于有提交。** 前两支载荷只写了取稿与改动两步，末尾的 `git config`、`git add -A`、`commit`、`push` 忘了拼进去。两次运行回执都是 success，仓里一笔未多——改动停在 runner 的工作副本里，跑完即散。第一支还叠了一层笨：先推了个占位内容，再推真载荷，占位那次把工作流登记成失败，真载荷那次也只落了文件。判有没有落地只认一条：`git log` 里那笔数据提交在不在。

**二、载荷与执行分开。** 补救没有重贴那四千多字节。另推一支 runner：`on: push: paths` 指向它自己，`apply` 段读回 `docs/ci/` 里那份载荷，以 `<<'PY'` 与十格缩进的 `PY` 切开、逐行剥十格、`exec` 执行，再照旧提交与推送，push 前套三回「不成则歇五秒、`pull --rebase` 再来」。载荷自此可以一次写好、多次重跑，而 runner 定形之后不必再动。这一轮四笔数据就是四支 runner 各跑一次的结果。

## 数

| 项 | 改前 | 改后 |
| --- | --- | --- |
| `docs/rounds/index-tail.md` | 78,230 | 80,091 |
| `docs/rounds/README.md` | 100,397 | 101,098 |
| `map.html` | 76,166 | 76,659 |
| `now.html` | 21,694 | 21,767 |
| `index.html` | 25,668 | 26,084 |
| `docs/publish-checks.md` | 25,948 | 27,069 |
| `docs/shortlink-inventory.md` | 25,126 | 25,830 |
| `docs/reading-map.md` | 65,012 | 65,779 |
| `docs/site-nav-audit.md` | 20,308 | 20,719 |
| 十六页合计 | 361,186 | 362,168 |

`docs/rounds/` 到 257 份（R36–R292）；补记页表行一百四十二条，数据 153–291。

## 待办池

- 主台账大段搬迁（`docs/optimization-log.md`，42,883 字节、400 行）：`blocked`，四笔仍占满一轮；解除条件不变，某轮只剩一到两笔就先搬一段。
- 私有仓 `cad2bim-final` 补 description：`blocked`，API 未验证可行，需网页端。
- `writing.html` head 三处 OG 短链：`blocked`，需后台登录。
- 四仓承载 issue（`oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track`）：`blocked`，`issue_write` 的 create 只渲染客户端表单。
- `docs/ci/` 这份新目录还缺一份 README，写清「载荷怎么写、runner 怎么读、为何放在 workflows 之外」：本轮未及，计一轮。

## 图

这一轮 0 张新生成图。站内既有短链一处未动，只换了五页的字节与行号。外链皆为三十天签名票据，到期需替换。
