# Round 361

2027-01-01。这一轮先找到了过去几十轮的一个真原因：`r360` 那两支 runner 的 `paths` 写错了，写的是载荷路径，不是 runner 自己的路径，所以 Actions 一次都没跑过。改正后，R360 压着的五笔数据笔全部落地，本轮的台账 A、台账 B、对账三笔也一并落地。

## 这一轮改了什么

先修通道：`.github/workflows/r361-index.yml`（`84001a1`，547 字节）与站点仓的 `r361-site.yml`（`2f739c4`，517 字节），`paths` 写回 runner 自身路径。两支一推即跑，数据笔逐笔落地：

- 索引两页 `f7a64c1`：补记页 168,386 → 169,656，主索引 175,021 → 176,277（份数句到三百二十四份、表体接第 359 行）。
- 站点三页 `6a3eaaf`：`map.html` 144,296 → 145,458、`now.html` 21,809 → 21,809、`index.html` 65,134 → 65,925。

然后补齐 R360 压着的三笔台账：

- 台账 A `794aff6`（载荷 `cda0ce6`、runner `9a4c718`）：`docs/publish-checks.md` 107,192 → 108,846（接 `### Round 360` 段），`docs/shortlink-inventory.md` 67,089 → 67,741（时点改 Round 360、表内三行字节改现量、末段接一条）。
- 台账 B 与对账 `68ef9e1`（载荷 `ff62966`、runner `3241ec9`）：`docs/reading-map.md` 109,460 → 110,137，`docs/site-nav-audit.md` 63,464 → 63,944，`docs/rounds/sums-audit.md` 5,942 → 6,015（表体接 `| R360 |` 行，72 字节，**插在表体 R359 之后，不在文件尾追加**）。

四份台账与对账页现在都到了 R360 口径，R360 那一轮欠的五笔全部结清。

## 数

| 文件 | 改前 | 改后 | 增 |
| --- | --- | --- | --- |
| `docs/rounds/index-tail.md` | 168,386 | 169,656 | +1,270 |
| `docs/rounds/README.md` | 175,021 | 176,277 | +1,256 |
| `map.html`（站点仓） | 144,296 | 145,458 | +1,162 |
| `now.html` | 21,809 | 21,809 | 0 |
| `index.html` | 65,134 | 65,925 | +791 |
| `docs/publish-checks.md` | 107,192 | 108,846 | +1,654 |
| `docs/shortlink-inventory.md` | 67,089 | 67,741 | +652 |
| `docs/reading-map.md` | 109,460 | 110,137 | +677 |
| `docs/site-nav-audit.md` | 63,464 | 63,944 | +480 |
| `docs/rounds/sums-audit.md` | 5,942 | 6,015 | +73 |

三页合计 231,239 → 233,192，十六页合计 469,173 → 471,126。十笔落库值与干跑值逐个全等，无一处估算。

## 通道

真正的病根就一句：`on: push: paths:` 里写的是**载荷**的路径（`docs/ci/r360-index.yml`、`ci/r360-site.yml`），而 runner 自己住在 `.github/workflows/` 下。两个路径永远碰不上，workflow 文件本身推多少次都不会触发自己。Defender 式的“等 80 秒、重推一次、再等 75 秒”都是无效排查，因为条件从头到尾不成立。

改正的办法很直：`paths` 写 `['.github/workflows/r361-index.yml']`——触发它的就是它自己，推它一定命中。两支一推，75–80 秒内数据提交就到。

一句教训写在这里：**`paths` 写触发文件自身的路径，不是它要改的文件。**往后新建 runner 先校这一行。

另有一处小偏差照实记：`r361-ledger-b.py` 落库 5,029 字节、本机 5,053 字节，差 24。原因是本机稿用 `'\uff08Round 359\uff09'` 转义写全角括号，推送时改成了字面全角括号，行为等价，断言一处没放宽。落库后重跑 `DRY=1` 得同一组 110,137 / 63,944 / 6,015，与本地稿一致，所以按落库版本落地。

## 待办池

- R361 自己的两笔（索引与站点补第 360 行）尚未做：本轮先结清 R360 的欠账。下一轮直接沿用 `r360-index.py` / `r360-site.py` 的模板改数。
- `docs/optimization-log.md` 自 Round 36 起未搬入，仍 42,883 / 400 行，`blocked`：每轮笔数占满预算。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，`blocked`：`issue_write` 的 create 只弹客户端表单、不落库。
- 私有仓 `cad2bim-final` 缺 description，`blocked`：需网页端补。
- `writing.html` head 三处 OG 短链，`blocked`：需后台登录。
- `map.html` 两段「表已排到第 N 行」说明近乎重复，是否收口成一段仍待定。

## 图

这一轮 0 张新生成图（连着第二百零四轮）。用户 2026-12-30 说过图片额度紧张、尽量别再生成，此后每轮只走文本与结构。页面里既有的 CDN 短链皆为三十天签名票据，到期需替换。
