# Round 390 · 五份描述型台账接上 R389

日期：2027-01-02（UTC+8）

## 改了什么

- `docs/publish-checks.md` 末尾新起 `### Round 389` 章：五段写全索引两页与站点三页的字节、行号与结构数，并记下 R388 未动站点正文故不立章。
- `docs/shortlink-inventory.md` 时点句改到 Round 389、页面合计改到 493,068，§一 的 `map.html` / `now.html` / `index.html` 三行换值，尾段续一段把这一轮三页增量拆开。
- `docs/reading-map.md` 时点句、首页与 Map 与 Now 三行字节与短号、五层表的主索引与补记与落点三行、表外两页字节句全推到 R389 截面，末尾续一段。
- `docs/site-nav-audit.md` 三行字节换值，`map.html` 那格链尾续上「R389 补第 383 行（记 R387）与第 384 行（记 R388）」，复算句添 R389 一句。
- `docs/rounds/sums-audit.md` 表体在 R387 行下插 R389 行（R388 未动站点，不插行）。

## 数

| 文件 | 改前 | 改后 | 差 |
| --- | --- | --- | --- |
| `docs/publish-checks.md` | 130,405 | **132,685** | +2,280 |
| `docs/shortlink-inventory.md` | 76,953 | **77,603** | +650 |
| `docs/reading-map.md` | 119,401 | **120,150** | +749 |
| `docs/site-nav-audit.md` | 73,775 | **74,608** | +833 |
| `docs/rounds/sums-audit.md` | 7,037 | **7,110** | +73 |

五份合计 407,571 → **412,156**（+4,585）。载荷 `28f69f4`（两支共一笔）、数据 `72f5c6f`，五数与本地干跑全等。

## 坑

1. A 载荷不管 `DRY=1` 还是真跑都不改变一件事：真跑会写盘。本轮第二次跑 A 时直接卡在 `assert pc_old == 130405`（实际 132,685），重跑前必须先 `git checkout -- .` 复位。
2. 推送后只比字节不够：A 的 docstring 里「把」变成了「将」（同为一个汉字，字节数一模一样，sha1 不同）。字节相同而哈希不同时得看 diff 才能安心；本轮 B 哈希全同、A 只差这一个字，不影响输出与断言。
3. `sums-audit.md` 的插行锚点只认 R387 行（R388 无行），插完 R389 行之后文件尾那枚重复的 R358 行照旧留着不动。
4. 台账笔不新增章头：`### Round 389` 章是给「真动过站点字节」那一轮立的，本轮只往章里添事实，不在本页另起 `### Round 390`。

## 待办池

- 下一轮索引笔与站点笔（①②），记 R389 与 R390：补记页接第 386、387 行（轮次 − 3）、`map.html` 接第 385、386 行（轮次 − 4），主索引份数句下一档「Round 36 到 Round 386，共三百五十二份」，`now.html` 台账句按轮次减三十六算份数。
- `docs/optimization-log.md` 仍未搬入 Round 36 起各段，blocked（每轮四~六笔数据占满单轮预算）。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，blocked（`issue_write` create 只弹客户端表单）。
- 私有仓 `cad2bim-final` 缺 description，需网页端补；`writing.html` head 三处 OG 短链仍 blocked。

## 图

本轮 0 张新生成图，连续第二百三十三轮。两份台账只引用既有 CDN 短链，属站点既有内容、非本轮产物。
