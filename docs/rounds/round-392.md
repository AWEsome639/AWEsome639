# Round 392 · 五份台账推到 R391 截面

日期：2027-01-02（UTC+8）

## 改了什么

- `docs/publish-checks.md` 追加 `### Round 391` 章（R390 只动台账、站点正文未动，按惯例不立章，故本章从 R389 跨到 R391）。
- `docs/shortlink-inventory.md` 时点句换到 Round 391、页面合计换到 495,016，§一 的 map 与 index 两行换值，尾段续一段。
- `docs/reading-map.md` 时点句、三页表、五层表四行、台账字节句一并推到 R391 截面，尾段续一段。
- `docs/site-nav-audit.md` 三行里两行换值、`map.html` 格的链尾续第 385、386 行，§四 续一句复算，尾段续一段。
- `docs/rounds/sums-audit.md` 表体在 R389 行下插 R391 行（R390 未动站点，不插）。

## 数

| 文件 | 改前 | 改后 | 差 |
| --- | --- | --- | --- |
| `docs/publish-checks.md` | 132,685 | **134,867** | +2,182 |
| `docs/shortlink-inventory.md` | 77,603 | **78,258** | +655 |
| `docs/reading-map.md` | 120,150 | **120,952** | +802 |
| `docs/site-nav-audit.md` | 74,608 | **75,486** | +878 |
| `docs/rounds/sums-audit.md` | 7,110 | **7,183** | +73 |

五份合计 412,156 → **416,746**（+4,590）。提交：载荷+runner 同笔 `fa74f97` → 数据 **`14f7b8d`**；五个文件的字节与 sha1 与本地真跑逐一对过，全等。

## 坑

1. `shortlink-inventory.md` 的 §一 不能照「三行都换值」写：本轮 `now.html` 字节没动（21,668 原地），now 那行 old == new，循环里的 `assert inv.count(n) == 0` 会直接红；改成对 now 行不替换。
2. `reading-map.md` 的 Now 行字节不变但短号变了（`0a728d0` → `9120db7`），照字节写替换会漏改短号；这类「数字同、号不同」的行得单独列一条 pair。
3. `site-nav-audit.md` 同理：三行里 now 那行一个字节不动，得单独断言 `| now.html | 21,668 | 11 |` 仍在位，不然会误以为整行被改坏。
4. 真跑过再跑必卡 `assert pc_old == 132685`，重跑前先 `git checkout -- .` 复位（`DRY=1` 不写盘）。

## 待办池

- 下一轮回到索引+站点笔（①②），记 R391 与 R392：补记页与主索引各添第 388 行（R391）与第 389 行（R392），份数句进到「Round 36 到 Round 388，共三百五十四份」；`map.html` 添第 387、388 行；`now.html` 四卡换 392–389；`index.html` 的 `Latest` 续两段。
- `docs/optimization-log.md` 仍未搬入 Round 36 起各段，blocked（每轮四~六笔数据占满单轮预算）。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，blocked（`issue_write` create 只弹客户端表单）。
- 私有仓 `cad2bim-final` 缺 description，需网页端补；`writing.html` head 三处 OG 短链仍 blocked。

## 图

本轮 0 张新生成图，连续第二百三十五轮。五份台账只改文字与表格行。
