# Round 184

- 日期：2026-12-31
- 本轮双仓三改：站点 `essay-harness.html`（Essay 001）补一节，归档 `docs/reading-map.md` 追平 R183 与自己这一轮，再建这一份档。
- 生图：0 张（连续二十八轮）。

## 改了什么

| 文件 | 改了什么 | 字节与 commit |
| --- | --- | --- |
| `essay-harness.html`（站点仓） | nav 补 Now（十四 → 十五项）；末尾「想验证的三件事」之前新开一节「这个类比什么时候别用」，三行表 + 两段 + 一句 blockquote；JSON-LD 补 `dateModified` | 13,909 → 15,628 · `9afc90d`（首笔 `5b843da`） |
| `docs/reading-map.md`（主页仓） | 两篇 Essay 的字节与「上次改」换成 R183 实值，「回答什么」各补半句；加 `essay-harness.html` 本行的新字节；时点句改 Round 184；台账表两格（逐轮 148 份、补记 8,166 与三十一行）；重写「只有一页不进 nav」那句 | 16,253 → 18,239 · `8a6ab247` |
| 本文件 | 新建 | 见下表 |

## 为什么先做这两件

四篇 Essay 里，Essay 001 是唯一还没有「边界」节的：003 在 R181 有了那张唯一指标表，002 与 004 在 R183 各补了失效条件与核对表，只剩这一篇讲类比的仍只有「塌陷处」而没有「别用」。「塌陷处」说的是这个类比哪里不成立，「别用」说的是哪种问法下它会把读者带错——后者更贴读者的用法：他手里通常已经有一个具体问题，需要知道能不能拿这个类比去回答。三行表将「能用 / 别用 / 只用前半句」分开，末尾那句判断标准收在「听的人会更想去改外围，还是更想去找那个住在里面的自己」。nav 同轮补 Now，与三篇兄弟页一致；此前只有这一页的 nav 里没有它。

`reading-map.md` 那一笔是 R183 留下的首项：两篇 Essay 的字节与「上次改」都还停在 R182 的旧值（11,853 与 `ed1d8a2`、12,670 与 `8efa097`）。同轮将「只有一页不进 nav」那句重写了一遍——它写于全站 nav 十项上下的时候，现在十六页里有十页带 Now、六页不带，逐页点过才敢写，并点名 `essay-harness.html` 这个「nav 十四项却没有 Now」的例外。

## 核过什么

- 三处既有短链出现次数未变：`WoW3RpWSap` 4、`9pDZfPz3AY` 1、`pWsZ4ZBFkb` 1。
- 已发布数字零改动：`essay-harness.html` 里的 66 只在页脚那一条（×1，未变）；355 / 420 / 121 / 84 本来就不在这一页。
- 十六页字节与「上次改」本轮全部现量现取：字节来自 `wc -c`，sha 来自全历史克隆的 `git log -1 --format=%h -- <file>`（浅克隆里这一步一律返回 HEAD，不能用）。
- `essay-harness.html` 正稿回执 15,628 字节、blob `3378519f` 与本地 `git hash-object` 一致；`reading-map.md` 回执 18,239、blob `8546f3ba` 与本地一致，回拉零行差。

## 事故与订正

`essay-harness.html` 首笔 `5b843da` 回执 `size` 15,628 与本地一字不差，但回拉 diff 抓着三处等长替换：进→迸（「被广播进瓶颈」）、铺→钺（「沿内壁铺开」）、抓→拓（「抓手就在结构层」）。三处都是常用字被敲成形近字，字节数完全不受影响，`size` 对不上才怪。同轮单开 `9afc90d` 整篇重写，回执 blob 才与本地 `git hash-object` 一致。

这条与 R180 那次正好配对：R180 是多敲一个「将」，`size` 差 3 字节当场露；这次是等长替换，`size` 一模一样，只有回拉 diff 抓得住。所以 `size` 一致不等于写对了，diff 这一步不能省。另记一笔：三处错字都落在既有正文里（不是新写的句子），说明「引用原句照抄」这件事照样会错，抄的时候比写的时候更容易松手。

## 待办池

- [x] `docs/reading-map.md` 同步 R183 两页 —— 本轮完成，并顺带同步自己这一轮。
- [ ] `essay-harness.html` 与 `essay-gates.html` 的 nav 仍差 One More 一项（十四项里有 Now 没有 One More），下一轮或再下一轮补齐。
- [ ] `writing.html` 改版（29,436 → 约 32,000）：JSON-LD 补 `numberOfItems:66` 与 `dateModified`、nav 补 One More / Colophon / Now、新开「How to read an entry」三条与「八列 → 三仓」体量表。32KB 单次内联仍未验证；本轮 15,628 与 18,239 两笔都是一次通过。
- [ ] 主索引 `docs/rounds/README.md` 并入 153–184 共三十二行：38KB 整篇内联判超预算，blocked。
- [ ] `map.html §06` 轮次表补 148–184：45.8KB 整篇内联超预算，blocked 第 37 轮。
- [ ] `writing.html` head 一段仍待 gh 后台登录：blocked 第 79 轮。
- [ ] 私有仓 `cad2bim-final` 缺 description：blocked 第 135 轮。
- [ ] 四仓（`oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track`）仍无承载 issue，`issue_write` create 只弹客户端表单。

## 本轮 commit

| 短 SHA | 文件 | 说明 |
| --- | --- | --- |
| `5b843da` | `essay-harness.html` | 首笔：新开「什么时候别用」+ nav Now + dateModified（三处形近字待订正） |
| `9afc90d` | `essay-harness.html` | 订正三处等长替换（进 / 铺 / 抓） |
| `8a6ab247` | `docs/reading-map.md` | 追平 R183 两页 + 本行 + 台账两格 + 重写 nav 那句 |
| 本文件 | `docs/rounds/round-184.md` | 本轮建档 |
