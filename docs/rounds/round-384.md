# Round 384 · 五份台账推到 Round 383 截面

日期：2027-01-02（UTC+8）

## 改了什么

- `docs/publish-checks.md` 新起 `### Round 383` 章，四段：索引两页 `681bd37`、站点三页 `1c1ca8f`、结构数、十六页合计。R382 曾动站点却无章，按既有惯例只给 R383 立章。
- `docs/shortlink-inventory.md` 时点句推到 Round 383、页面合计改 487,190，§一 表里 `map.html` / `now.html` / `index.html` 三行换字节，末尾回核清单补 R383 一条。
- `docs/reading-map.md` 时点句换 Round 383，页表三行换字节与「上次改」短号 `1c1ca8f`，五层表将主索引 185,770 / 补记 189,470（表行二百三十条、数据 153–379）/ 落点顺序第 378 行一并换新，台账字节句改 126,433 与 75,656，文末补一段 R383。
- `docs/site-nav-audit.md` 三页字节格换新，`map.html` 那格链尾续「R383 补第 377 行（记 R381）与第 378 行（记 R382）」，复算清单续 R383 一笔，文末补一段。
- `docs/rounds/sums-audit.md` 表体在 R381 行后插 R383 行。

## 数

| 文件 | 改前 | 改后 | 差 |
| --- | --- | --- | --- |
| `docs/publish-checks.md` | 124,678 | **126,433** | +1,755 |
| `docs/shortlink-inventory.md` | 75,009 | **75,656** | +647 |
| `docs/reading-map.md` | 117,543 | **118,149** | +606 |
| `docs/site-nav-audit.md` | 71,209 | **72,058** | +849 |
| `docs/rounds/sums-audit.md` | 6,818 | **6,891** | +73 |

五份合计 395,257 → **399,187**（+3,930）。

## 坑

1. 断言「某个短号在文里出现几次」要连自己这一轮新写的那段算进去：`reading-map.md` 里 `1c1ca8f` 是四处（页表三行 + 新段），`site-nav-audit.md` 里 `155,130` 是三处（表格 + 新段里两处）。按「只有表格那几处」写会红。
2. A 载荷的 `pc_old == 124678` 是防重入的闸——本地写完再跑第二遍必红，验第二遍要 `git checkout -- .` 复位；CI 里同一个闸也让重复触发变成红灯，而不是把章追加两遍。
3. 核对单 R381 章将三页合计写成 247,342，逐页相加实为 247,331（71,868 + 153,799 + 21,664），差 11 是笔误。本轮不删旧字，只在 R383 章末注明并按现量用 247,331 → 249,256。

## 待办池

- `docs/optimization-log.md` 仍未将 Round 36 起各段搬进主台账，blocked，原因同前：每轮四~六笔数据占满单轮预算。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，blocked（`issue_write` create 只弹客户端表单）。
- 私有仓 `cad2bim-final` 缺 description，需网页端补。
- 下一轮回到「索引 + 站点」两笔：索引两页补 R383、R384 两行，站点三页补 `map.html` 第 379 行、`now.html` 四卡换到 383–380、`index.html` 的 `Latest` 续 R383 段。

## 图

本轮 0 张新生成图，连续第二百二十七轮。两仓页面里只见既有 CDN 短链，属站点既有内容。
