# Round 183

- 日期：2026-12-31
- 本轮改两页：`essay-harness-cost.html`（Essay 002）与 `essay-payoff.html`（Essay 004），都是只增不改。
- 生图：0 张（连续二十七轮）。

## 改了什么

| 文件 | 改了什么 | 字节与 commit |
| --- | --- | --- |
| `essay-harness-cost.html` | nav 补 Now（十一 → 十二项）；新开第六节「『便宜一个数量级』在什么情况下不成立」，三行表 + 两段 + 一句 blockquote；JSON-LD 补 `dateModified` | 11,853 → 13,343 · `17bc374` |
| `essay-payoff.html` | nav 补 Now（十三 → 十四项）；新开第五节「这四个数怎么自己核一遍」，四行表 + 两段；JSON-LD 补 `dateModified` | 12,670 → 14,370 · `d4260d9` |

## 为什么先改这两篇

Essay 002 里那句「后者便宜一个数量级」是全文最强的一句量化结论，却没有一处交代它什么时候失效。三种情形能让它反向：任务只有一两步时固定开销占大头、改动会牵动评测集要重建基线、harness 是多人共享的于是成本从钱转成协调。补一节边界，比再加三个成功例子有用；末了那句 blockquote 将结论收到「可逆性才是数量级差的来源」，与前文「可回滚」那条对上。

Essay 004 的数字密度最高（84 / 18 / 66 / 前 3.7% / 7-190 / 10-469），而「前 3.7%」与「7 / 190」本来是同一个数、10 / 469 是另一场——这层关系原页里没有明写，很容易被当成两场成绩相加，或反过来被平均成「中等」。新增的核对表将四行数各自的来源与算法摊开，并写明 7 ÷ 190 ≈ 3.7%，是同一条成绩而不是第三个数。

## 核过什么

- 两页既有 CDN 短链逐条计数一致：`essay-harness-cost.html` 7 处（`ZlHqk2R0nA`×4、`VoqsTAGmyR`、`VDkKAETLaS`、`Zex2AME00i`）；`essay-payoff.html` 8 处（`RBWs9omT8i`×4、`SsjFGRbULz`、`KVwhtNDXdR`、`LjDXZI6DyQ`、`dwmCu3bUlu`）。
- 已发布数字零改动：84 / 18 / 66 / 72+6+1+3+1+1 / 前 3.7% / 7-190 / 10-469 全部照原文，未加未减；两页正文里原有的 355、0.8084、0.7743 也一字未动。
- 回执与本地：`essay-harness-cost.html` 回执 `size` 13,343 与本地 `git hash-object` `892e1377…` 一致，回拉零行差；`essay-payoff.html` 回执 `size` 14,370，回拉仅差结尾换行（服务器补一个 `\n`，原文末尾无换行），正文零差、blob `ba7f33a1`。
- 新算过一遍才敢写进「怎么核」那张表：72+6+1+3+1+1 = 84；84 − 18 = 66；7 ÷ 190 ≈ 3.68% ≈ 3.7%。三个都自洽。

## 事故与订正

- 首笔 `b4c12be` 是一次空提交：回执里 `commit` 有 SHA，但 `content.sha` 与 `size` 仍是旧值（`14b26138` / 11,853），`git diff-tree` 对父提交零改动、树哈希与父提交完全相同。判断是内容没有真正送达，不是抄错字；同参数重推一笔 `17bc374` 即落地，`size` 13,343 与本地一致。线上从未被改坏，所以没走「写回」流程，但两笔都留史、不 amend。
- 结尾换行：`essay-payoff.html` 原文末尾没有 `\n`，写入后多出 1 字节。属服务端行为，不订正（R182 补记页是反向：本地多一个空行，线上被吃掉 1 字节）。
- 本文件首笔里有一处形近字被敲成了繁体「牽」（应为「牵」），同轮单开一笔订正，字节数不变、只换这一字。

## 待办池

- [ ] `writing.html` 改版（29,436 → 约 32,000）：JSON-LD 补 `numberOfItems:66` 与 `dateModified`、nav 补 One More / Colophon / Now、新开「How to read an entry」三条与「八列 → 三仓」体量表。32KB 单次内联仍未验证；本轮两笔 13KB、14KB 均一次通过。
- [ ] `docs/reading-map.md` 同步本轮两页字节（`essay-harness-cost.html` 13,343 / `17bc374`、`essay-payoff.html` 14,370 / `d4260d9`）—— 下一轮第一件事。
- [x] 补记页第 183 行（本轮已追加，回拉零行差）。
- [ ] 主索引 `docs/rounds/README.md` 并入 153–183 共三十一行：38KB 整篇内联判超预算，blocked。
- [ ] `map.html §06` 轮次表补 148–183：45.8KB 整篇内联超预算，blocked 第 36 轮。
- [ ] `writing.html` head 一段仍待 gh 后台登录：blocked 第 78 轮。
- [ ] 私有仓 `cad2bim-final` 缺 description：blocked 第 134 轮。
- [ ] 四仓（`oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track`）仍无承载 issue，`issue_write` create 只弹客户端表单。

## 本轮 commit

| 短 SHA | 文件 | 说明 |
| --- | --- | --- |
| `b4c12be` | `essay-harness-cost.html` | 空提交（内容未送达，留史） |
| `17bc374` | `essay-harness-cost.html` | 第六节边界表 + nav Now + dateModified |
| `d4260d9` | `essay-payoff.html` | 第五节核对表 + nav Now + dateModified |
| 本文件 | `docs/rounds/round-183.md` | 本轮建档 |
