# Round 388 · 五份台账推到 R387 截面

日期：2027-01-02（UTC+8）

## 改了什么

- `docs/publish-checks.md` 新起 `### Round 387` 章（本轮真动过站点三页，按惯例立章），五段：索引两页两行与份数句、站点三页与逐页增量、结构数现量、十六页合计、以及本轮不必单立的 R386 章说明（R386 只动台账）。
- `docs/shortlink-inventory.md` 时点句推到 Round 387、页面合计改 491,105，§一 表改三行（`map.html` 157,794、`now.html` 21,653、`index.html` 73,724），文末续一节 R387 的总账段。
- `docs/reading-map.md` 时点句推 Round 387，页表三行换字节与短号 `c62cc14`，五层表推到主索引 187,678 / 止第 383 行、补记 193,132 / 表行二百三十四条（数据 153–383）、落点第 382 行，表外那句的台账字节换 130,405 与 76,953，文末添 R387 段。
- `docs/site-nav-audit.md` 三行字节换 157,794 / 21,653 / 73,724，`map.html` 那格链尾续上「R387 补第 381 行（记 R385）与第 382 行（记 R386）」，§四 末添「R387 复算 491,105（三页净涨 1,964：`map.html` 1,332、`now.html` 13、`index.html` 619）」。
- `docs/rounds/sums-audit.md` 表体在 R385 行后插 `| R387 | c62cc14 | 73,724 | 157,794 | 21,653 | 491,105 | 491,105 | 0 |`。

## 数

| 文件 | 改前 | 改后 | 差 |
| --- | --- | --- | --- |
| `docs/publish-checks.md` | 128,329 | **130,405** | +2,076 |
| `docs/shortlink-inventory.md` | 76,306 | **76,953** | +647 |
| `docs/reading-map.md` | 118,776 | **119,401** | +625 |
| `docs/site-nav-audit.md` | 72,915 | **73,775** | +860 |
| `docs/rounds/sums-audit.md` | 6,964 | **7,037** | +73 |

五份合计 403,290 → **407,571**（R385 截面 → R387 截面）。干跑五数 130,405 / 76,953 / 119,401 / 73,775 / 7,037，与 CI 落库后 `git ls-tree -l` 逐一全等。

## 坑

1. 断言「新数字出现几次」必须先数现量：`site-nav-audit.md` 里 `21,653` 只该有两处（§一 表行 + 本段），旧数字 `21,640` 的历史段不跟着变；本轮第一版按三处写，干跑直接红在 `assert na_new.count("21,653") == 3`。
2. B 载荷里 `PC_S`/`INV_S`（130,405 / 76,953）必须在 A 真跑之后才成立，验两支的次序只能是「A 真跑 + B `DRY=1`」；脚本推上去后要在干净克隆（`/tmp/r388/verify`）里整套重跑一遍，五个数全对才等 CI。
3. 载荷与 runner 仍分两笔推最稳：第一笔推两支护载不触发任何 workflow，第二笔只推 runner 才触发，把「脚本已就位」与「触发」解耦；R387 的一笔写法省一个 commit，但排查时不如两笔清楚。
4. 本地克隆里先真跑过 A 会让工作树脏，推前要 `git stash -u`，否则 `git diff --stat` 会把本地试跑当成远端改动来读。

## 待办池

- 下一轮回索引+站点笔（①②），把 R387、R388 两轮记进去：补记页接第 384、385 行（各记 R387、R388），主索引接同两行、份数句推到三百五十份；站点 `map.html` 接第 383、384 行（行号 = 轮次 − 4）、`now.html` 四卡换 388–385、`index.html` 的 `Latest` 续两段。
- `docs/optimization-log.md` 仍未将 Round 36 起各段搬进主台账，blocked，原因同前（每轮四~六笔数据占满单轮预算）。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，blocked（`issue_write` create 只弹客户端表单）。
- 私有仓 `cad2bim-final` 缺 description，需网页端补。
- `writing.html` head 三处 OG 短链需后台登录，blocked。

## 图

本轮 0 张新生成图，连续第二百三十一轮。本站页面仍只用既有 CDN 短链，属站点既有内容、非本轮产物。
