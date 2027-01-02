# Round 418 — 五份台账推到 R417 截面（核对单新起「Round 417」章，另三份同笔换值）

2027-01-02。这一轮是台账笔（③④+⑤）：两支载荷、一笔数据、一支订正、一笔建档。

## 一、改了什么

1. 台账甲 `7207739`（「ci: add round 418 ledger payloads and runner」）推 `docs/ci/r418-ledger-a.py` 与 `docs/ci/r418-ledger-b.py`、runner `.github/workflows/r418-ledgers.yml`，出数据 `ca2ecd9`（「docs: five ledgers to the round 417 cross-section」）：`publish-checks.md` 在第 890 行那两处尾部空行之前新起 `### Round 417` 一章，五段照旧——索引两页、站点三页、另记两处、结构数、十六页合计；`shortlink-inventory.md` 时点句换到 Round 417 与 521,415，逐页表三行换到 178,090 / 21,936 / 83,455，尾接 R417 一条；`reading-map.md` 时点句换到 Round 417，首页、Map、Now 三行的字节与落库号一并换到 `01cf1ca`，主索引 202,866 字节、表体止于第 412 行，补记 221,873 字节、表行二百六十四条、数据 153–413，表外那句的核对单与短链总账字节随甲同笔换值，尾接 R417 一条；`site-nav-audit.md` 三页字节换新、`map.html` 的补行记续上「R417 补第 411 行（记 R415）与第 412 行（记 R416）」，复算句续 521,415，尾接 R417 一条；`sums-audit.md` 表体接一行 `| R417 |`。
2. 订正 `b5b2c66`（「ci: add round 418 nav order fix and runner」）推 `docs/ci/r418-fix.py` 与 runner `.github/workflows/r418-fix.yml`，出数据 `b0a7a63`（「docs: put the round 417 nav paragraph after round 415」）：甲那一笔在 `site-nav-audit.md` 尾部插段时插错了位置，新段落在 R415 段之前，两支载荷的字节数与 sha1 全对、只有顺序反了；这一笔将两段换位，中间空行归一为一处，字节 86,710 → 86,709。
3. 建档 `round-418.md` 是本轮最后一段活。

## 二、数

| 文件 | 前 | 后 | 差 | 行数 |
| --- | --- | --- | --- | --- |
| `docs/publish-checks.md` | 160,728 | 163,053 | +2,325 | 890 → 901 |
| `docs/shortlink-inventory.md` | 85,611 | 86,152 | +541 | 298 → 299 |
| `docs/reading-map.md` | 127,418 | 128,038 | +620 | 527 → 529 |
| `docs/site-nav-audit.md` | 85,839 | 86,710 → 86,709 | +871 / +870 | 273 → 276 → 275 |
| `docs/rounds/sums-audit.md` | 8,132 | 8,205 | +73 | 115 → 116 |

五份合计 467,728 → **472,157**（+4,429）。`sums-audit.md` 新行 72 字节，与 R413 起各行等宽。

sha1：`a6878320ea` / `0747debeb8` / `af77795af4` / `7549f7c1ca` → `77e74cac12` / `3cc6f8fffc`。前四份与本机真跑逐字节全等；导航审计那份按订正后的值记账，两代都对得上干跑输出。

## 三、为何

上一轮 R417 是索引与站点笔，页面换了三页（map 到第 412 行、now 四卡 416–413、`Latest` 到 R416），索引两页也各长了一截，可五份描述型台账还停在 R415 截面。这一笔将五份一起推到 R417，让台账与页面重新同年同月，往后追「某页哪一轮改过几次」时不会先撞上一个欠账的截面。

## 四、坑

1. **尾部插段要按「旧尾段下标 + 1」定位，不能按「空行下标」定位。** `reading-map.md` 那一处切在 `R[:525]`（第 524 格是旧尾段、第 525 格是空行），插完新段正好在旧段之后；`site-nav-audit.md` 那一处切在 `N[:270]`，而第 270 格本身就是旧尾段 R415，于是新段插到了旧段前面。
2. **字节与 sha1 都查不出顺序错。** 两段的文字与字节完全相同，换位前后总字节、行数、断言全过，只有抽尾部几行看一眼才看得出先后。往后凡在文件尾追加段落，落库后要 `tail -6` 看一眼轮号是否升序。
3. 反斜杠单引号那件事这一轮又遇一次：载荷里凡写 `M.count('<tr><td>409</td>')` 一类，内联进推送参数要双写一层；改双引号可绕开，但出口字节会跟着变，须重跑干跑重取 EXPECT。
4. 推送参数的 content 只许逐字复制本机真跑过的那份正文。这一轮两份载荷都照抄，五份 sha1 一次全对。

## 五、待办池

- `docs/optimization-log.md`（42,883，400 行，止于 Round 35）R36 起各段仍未搬入主台账；连续多轮 blocked，原因是每轮四到六笔数据占满单轮预算。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue；blocked，`issue_write` 的 create 只弹客户端表单、不落库。
- 私有仓 `cad2bim-final` 缺 description，需网页端补；blocked。
- `writing.html` head 三处 OG 短链需后台登录；blocked。
- `sums-audit.md` 文件尾那枚与表体重复的 R358 行按「只加不删」保留，写这一页只往表体插行。

## 六、图

0 张，连续第二百六十一轮。外链一律沿用既有 CDN 短链，均为三十天签名票据，到期需替换。
