# Round 363

2027-01-01。这一轮专治上一轮欠下的债：台账 A、台账 B、对账三样一次补齐，把四份描述型台账与对账页一起推到 Round 362 截面。两支载荷、一支 runner、一笔落库，五个文件全部兑现，与干跑值逐字相同。

## 这一轮改了什么

两支载荷分开写，runner 一支跑完两个：

- 台账 A（`c571c76` 载荷、`9fcca90` runner）：`docs/publish-checks.md` 108,846 → **110,463**（接 `### Round 361` 与 `### Round 362` 两段，前段记 R361 补 R360 三笔与站点的 `paths` 修正，后段记 R362 的索引与站点）；`docs/shortlink-inventory.md` 67,741 → **68,352**（时点句换到 Round 361、合计换到 472,816，§一 表内 `map.html` 146,677 / `now.html` 21,930 / `index.html` 66,275 三行换值，尾段接 Round 361–362）。
- 台账 B（`4458832` 载荷）：`docs/reading-map.md` 110,137 → **110,802**（时点句的全角括号换到 Round 361，页表三行字节与短号 `6a3eaaf` → `709b9f6`，表外那句台账字节换成 110,463 与 68,352，尾接两段）；`docs/site-nav-audit.md` 63,944 → **64,677**（index / map / now 三行换值，`map.html` 那行的链尾加一句「R361 补第 360 行」，十六页复算长段尾添 R361 与 R362 两节，§五 插 R361、R362 两条）；`docs/rounds/sums-audit.md` 6,015 → **6,088**（表体 R360 行后插 `| R362 | \`709b9f6\` | 66,275 | 146,677 | 21,930 | 472,816 | 472,816 | 0 |`，不往文件尾追加）。

数据笔：`5451570`（五文件一笔落库）。

## 数

| 文件 | 改前 | 改后 | 增 |
| --- | --- | --- | --- |
| `docs/publish-checks.md` | 108,846 | 110,463 | +1,617 |
| `docs/shortlink-inventory.md` | 67,741 | 68,352 | +611 |
| `docs/reading-map.md` | 110,137 | 110,802 | +665 |
| `docs/site-nav-audit.md` | 63,944 | 64,677 | +733 |
| `docs/rounds/sums-audit.md` | 6,015 | 6,088 | +73 |

两份载荷的落库字节与本机 `cmp` 全等（3,580 与 4,171），五文件现量与干跑值也全等。

## 通道

这一轮试了一个新拼法：两个载荷先各自推上，再推一支 runner 顺序跑两个脚本、五文件一次 `git add` 一次 `git push`。相比过去「台账 A 一支、台账 B 一支」的顺序跑，少一次 `git push` 竞争与非快进风险，也少一次等待；代价是对账行与 B 笔同提交，若以后要拆开回查，得看 `git show` 的文件列表。七十五秒内落地，无重试。

## 待办池

- `docs/optimization-log.md` 自 Round 36 起未搬入，仍 42,883 / 400 行，`blocked`：每轮笔数占满预算。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，`blocked`：`issue_write` 的 create 只弹客户端表单、不落库。
- 私有仓 `cad2bim-final` 缺 description，`blocked`：需网页端补。
- `writing.html` head 三处 OG 短链，`blocked`：需后台登录。
- `map.html` 两段「表已排到第 N 行」说明仍差着一轮（360 与 359），是否收口成一段未定。
- 下一轮回到正路：索引两页接第 361 行 + 站点三页（`map.html` 第 361 行、`now.html` 四卡 361–358、`index.html` 续 R361 段）。

## 图

这一轮 0 张新生成图（连着第二百零六轮）。图片额度自 2026-12-30 起一直紧，此后只走文本与结构。页面里既有的 CDN 短链皆为三十天签名票据，到期需替换。
