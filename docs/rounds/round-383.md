# Round 383 · 索引与站点接上 Round 381、Round 382

日期：2027-01-02（UTC+8）

## 改了什么

- 补记页 `docs/rounds/index-tail.md` 接上第 378、379 两行，分别记 Round 381 与 Round 382；表体数据行二百二十五条 → 二百二十七条，末行是第 379 行。
- 主索引 `docs/rounds/README.md` 同步两行，份数句由「Round 36 到 Round 376，共三百四十二份」推到「Round 36 到 Round 378，共三百四十四份」。
- `map.html` 补第 377、378 两行，第六节 `<tr><td>` 行由 388 到 390；表后那一整段的起句「表已排到第 376 行」改成第 378 行，链尾续「第 377 行是 Round 381 补的，第 378 行是 Round 382 补的」。
- `now.html` 四卡换成 382–379，台账句推到 `round-382.md` / 三百四十六份 / 二百二十七条 / 十八万九千四百七十字节 / 第 379 行。
- `index.html` 的 `Latest` 续 R381、R382 两段，尾句「分轮记录见第 380 轮」推到第 382 轮。

## 数

| 文件 | 改前 | 改后 | 差 |
| --- | --- | --- | --- |
| `docs/rounds/index-tail.md` | 187,609 | **189,470** | +1,861 |
| `docs/rounds/README.md` | 184,817 | **185,770** | +953 |
| `map.html` | 153,799 | **155,130** | +1,331 |
| `now.html` | 21,664 | **21,640** | −24 |
| `index.html` | 71,868 | **72,486** | +618 |

十六页合计 485,265 → **487,190**（三页净涨 1,925：`map.html` 1,331、`now.html` −24、`index.html` 618）。

## 坑

1. 表后句的改写必须放在插行**之前**。先插后改的话，`M[p + 2]` 已经指向新插的第一行，`replace` 静默落空，排字仍能跑通，只是少了 68 字节——这一轮头一次排字就是照这个错序写的，靠 `now.html` 那条「−24 应恰好等于换卡差」才反推出来。
2. `list.count("……")` 数的是**相等**的元素，不是包含，拿它查长句必然报 0；改 `sum(1 for l in B if 子串 in l)`。
3. `index.html` 末行带一个尾空串，末四行断言要按 `['</div>', '</body>', '</html>', '']` 量，按末三行量会红。

## 待办池

- 「台账在前、索引站点在后」这一轮已经补齐，两边同到 R382 截面；下一轮回到台账笔，把五份从 R381 推到 R383（R382 曾动站点、R383 也动了，故 `publish-checks.md` 会有 `### Round 383` 章）。
- `docs/optimization-log.md` 仍未把 Round 36 起各段搬进主台账，连续多轮 blocked，原因同前：每轮四~六笔数据占满单轮预算。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，blocked。
- 私有仓 `cad2bim-final` 缺 description，需网页端补。

## 图

本轮 0 张新生成图，连续第二百二十六轮。两仓页面里只见既有 CDN 短链，属站点既有内容。
