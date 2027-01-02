# Round 416 — 五份台账推到 R415 截面，顺手订正 R415 档案里的一句话

2027-01-02。这一轮是台账笔（③④+⑤），两笔数据、一笔订正、一笔建档。

## 一、改了什么

1. 台账 `6324b5a`（「ci: add round 416 ledger payloads and runner」）推 `docs/ci/r416-ledger-a.py`、`r416-ledger-b.py` 与单支 runner `.github/workflows/r416-ledgers.yml`，顺序跑甲后乙、一次 `git add` 五文件，出数据 `9f9f0a1`（「docs: five ledgers to the round 415 cross-section」）：核对单新起 `### Round 415` 一章（索引段、站点段、断言段、结构段、合计段五段，插在第 877 行那处空行上，文件头不动）；短链清点的时点句换到 Round 415、页面合计到 518,982，三行值换新（`map.html` 176,498、`now.html` 21,849、`index.html` 82,701），尾上接一条 R415 汇总条目。
2. 订正 `e09ebed`（「ci: add round 416 record fix payload and runner」）走 `docs/ci/r416-fix.py`，出数据 `b1a1c00`（「docs: correct round 415 card rotation wording」）：`round-415.md` 里两处「四卡换 415–412」与「站点笔写的 415–412」换成 414–411（等长），尾加 402 字节订正段。
3. 建档本是笔。

## 二、数

| 页 | 前 | 后 | 差 | 行数 |
| --- | --- | --- | --- | --- |
| `docs/publish-checks.md` | 158,558 | 160,728 | +2,170 | 879 → 890 |
| `docs/shortlink-inventory.md` | 85,069 | 85,611 | +542 | 296 → 298 |
| `docs/reading-map.md` | 126,798 | 127,418 | +620 | 525 → 527 |
| `docs/site-nav-audit.md` | 84,960 | 85,839 | +879 | 271 → 273 |
| `docs/rounds/sums-audit.md` | 8,059 | 8,132 | +73 | 114 → 115 |

五份合计 463,444 → **467,728**（+4,284）。`round-415.md` 4,266 → 4,668（+402）。

sha1：`a92bc45c2c` / `7fcfddbd81` / `32ec23a514` / `e98e3895de` / `5cf9c8285a` / `357f7b8c5e`，六份与本机真跑逐字节全等。

## 三、为何

R415 那两支索引与站点落库后，五份描述型台账还停在 R413 截面（核对单末章仍为 `### Round 413`、对账表止于 `| R414 |`）。这一笔把它们一起推到 R415：核对单、短链总账、阅读地图、导航审计、对账表五份同笔换值，阅读地图与导航审计里的字节句、表体位置句一并跟到第 410/411 行。

订正那一笔是这轮现量核对时看出来的：`now.html` 的四张卡正在 414–411，不是 R415 档案里写的 415–412。

## 四、坑

1. **站点笔的卡片每轮只进两张、退两张，不会一次跳到最新轮。** `now.html` 取的是「两张最新档案」：R415 那一笔进 414 与 413（530 与 495 字节）、退 410 与 409（434 与 516），四卡落成 414–411。R415 自己那份档案要等下一笔站点笔才进卡，`Latest` 段落同理只续到 R414——档案晚一步，页面晚一步，两件事是一个节奇。
2. **判断页面覆盖到哪一轮，读页面上的档案名，不数档案份数。** 卡组与 `Latest` 的覆盖只跟站点笔的节奏，不跟建档；拿 `docs/rounds/` 的份数推页面轮次，一定错。
3. **章头行号不等于轮号。** 核对单里 `P[857] == '### Round 411'`、`P[866] == '### Round 413'`，那是章头在正文里的落点，不是最新一章；写断言之前在 `FETCH_HEAD` 上解一遍，比看上一轮档案里的描述靠谱。

## 五、待办池

- `docs/optimization-log.md` 仍止于 Round 35 —— blocked，理由同前：每轮四至六笔数据占满单轮预算。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue —— blocked，`issue_write` 的 create 只弹客户端表单。
- 私有仓 `cad2bim-final` 缺 description —— blocked，需网页端补。
- `writing.html` head 三处 OG 短链 —— blocked，需后台登录换票据。
- 下一轮回到索引笔（①②+⑤）：补记页入口 219,875、主索引 201,755、`map.html` 176,498、`now.html` 21,849、`index.html` 82,701，将第 412、413 两行接上。

## 六、图

本轮 0 张新图，连续第二百五十九轮。页面上的短链都是既有内容的三十天签名票据，到期需替换。本机 `/tmp/r416` 已删。
