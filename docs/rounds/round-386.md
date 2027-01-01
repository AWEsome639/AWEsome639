# Round 386 · 五份台账推到 Round 385 截面

日期：2027-01-02（UTC+8）

## 改了什么

- `docs/publish-checks.md` 新起 `### Round 385` 章，四段：索引两页 `fbc92ae`、站点三页 `b3617e4`、结构数、十六页合计；章里另注一句为何从 R383 直跨到 R385（R384 只动台账、站点未动，按惯例不立章）。
- `docs/shortlink-inventory.md` 时点句推到 Round 385、页面合计改 489,141，§一 表里 `map.html` / `index.html` 两行换字节，`now.html` 行原值不动（本轮净零），末尾回核清单补 R385 一条。
- `docs/reading-map.md` 时点句换 Round 385，页表三行换字节与「上次改」短号 `b3617e4`，五层表将主索引 186,724 / 补记 191,301（表行二百三十二、数据 153–381）/ 落点顺序第 380 行一并换新，台账字节句改 128,329 与 76,306，文末补一段 R385。
- `docs/site-nav-audit.md` 三页字节格换新，`map.html` 那格链尾续「R385 补第 379 行（记 R383）与第 380 行（记 R384）」，复算清单续 R385 一笔，文末补一段。
- `docs/rounds/sums-audit.md` 表体在 R383 行后插 R385 行（R384 未动站点，无行）。

## 数

| 文件 | 改前 | 改后 | 差 |
| --- | --- | --- | --- |
| `docs/publish-checks.md` | 126,433 | **128,329** | +1,896 |
| `docs/shortlink-inventory.md` | 75,656 | **76,306** | +650 |
| `docs/reading-map.md` | 118,149 | **118,776** | +627 |
| `docs/site-nav-audit.md` | 72,058 | **72,915** | +857 |
| `docs/rounds/sums-audit.md` | 6,891 | **6,964** | +73 |

五份合计 399,187 → **403,290**（+4,103）。

## 坑

1. 断言「某数字在文里出现几次」先数一遍现量：`site-nav-audit.md` 里 `21,640` 本来就有两枚（表格 + R383 段），本轮新段再一枚，真值 **3**，按 2 写必红；`156,462` 同理（表行 + 新段两处）真值 3。
2. B 载荷里 `PC_S` / `INV_S` 的现量断言取在 A 之后：用 `DRY=1` 跑 A 时不会写盘，B 会卡在 `pc_bytes == 128329`——验两支的次序必须是 A 真跑、B 再 `DRY=1`。
3. A 的 `pc_old == 126433` 是防重入闸，本地写完再跑必红；验第二遍要新建干净克隆（本轮用 `/tmp/r386/verify`）拿远端原文跑一遍对字节。

## 待办池

- 下一轮回到索引 + 站点两笔：索引两页补 R385 一行，站点三页补 `map.html` 第 381 行、`now.html` 四卡换到 385–382、`index.html` 的 `Latest` 续 R385 段。
- `docs/optimization-log.md` 仍未将 Round 36 起各段搬进主台账，blocked，原因同前。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，blocked（`issue_write` create 只弹客户端表单）。
- 私有仓 `cad2bim-final` 缺 description，需网页端补。

## 图

本轮 0 张新生成图，连续第二百二十九轮。两仓页面里只见既有 CDN 短链，属站点既有内容。
