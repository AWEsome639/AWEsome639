# GitHub 优化台账

每一轮都真实动一下，做完记一笔：改了什么、为什么、commit、消耗了多少图。

## Round 1 · 2026-12-28

- `assets/header-dark.svg` + `assets/header-light.svg`（1280×300 主题自适应头图）
- README 重排：头图 → 徽章 → 定位 → 仓库地图 → 原有内容，事实零改动
- **commit**：`c925dd5a`、`16f05811`、`58d7123b`

## Round 2 · 2026-12-28

- 生图 12 张；README 3 张封面；站点 hero + 4 张卡片封面 + 成就环 + 写作封面；og / twitter 换分享卡
- `projects.html`、`sitemap.xml`、`robots.txt`
- **commit**：`aad8e183`、`cf000488`、`dfdc7747`

## Round 3 · 2026-12-28

- 再生 6 张；`oj-solutions`、`shihai-harness` 首封面；新建 `gallery.html`（18 张）
- **commit**：`597ddcec`、`adfd9ff8`、`f4c1c197`、`3f9d9549`、`b684bc1b`

## Round 4 · 2026-12-28

- 再生 3 张；`one-more` 竖版棋盘头图、`data-science-competitions` 排名台阶封面；gallery 21 张
- **commit**：`26fff00e`、`3673ad6d`、`9e21743b`、`c1bc1b2a`、`748015c5`

## Round 5 · 2026-12-28

- 再生 5 张；四个无图小仓全部加首屏封面；gallery 26 张
- **commit**：`284ae0e4`、`ebbffe41`、`8a137c63`、`9ca0bd3a`、`c937af57`、`9ed26d78`

## Round 6 · 2026-12-28

- 再生 3 张；`one-more` 局域网宽图、`oj-solutions` 第二图、`cad2bim-task002` 首图
- **commit**：`0f436f67`、`0ce5555e`、`cacb995b`、`0cd3418b`

## Round 7 · 2026-12-28

- 再生 2 张；`writing.html` 整页重写（22531 → 24883 bytes）；66 条笔记脚本比对 66/66
- **commit**：`faf1272f`、`f03bdef8`、`db13482c`

## Round 8 · 2026-12-28

- 第一篇独立文章页 `essay-harness.html`；gallery 26 → 33
- **commit**：`6210e37f`、`3b95392c`、`5f4f1720`

## Round 9 · 2026-12-28

- 新建 `essays.html`（Published + Queue）；`index.html` 重写，导航加 Essay、Essay 卡、“18 covers”→“33 covers”
- **commit**：`32639d05`、`adba6e17`、`042cc8f1`

## Round 10 · 2026-12-28

- **Essay 002**（`essay-harness-cost.html`）；`essays.html` 两篇；`data-science-competitions` 第二封面
- **commit**：`d305d6cc`、`7a90fc17`、`eafeda2e`

## Round 11 · 2026-12-28

- `shihai-harness` 第二封面（校验环）；`onemore-privacy` 首封面（空盒边界）
- `index.html` 重写：Essay 区块两篇并列，导航 `Essay`→`Essays`
- **commit**：`1cde8a6b`、`cf6f19b5`、`d7f9db95`

## Round 12 · 2026-12-28

- `gallery.html` 33 → **41 张**，Round 9–12 分组；副标题图数改为运行时计算（`querySelectorAll('figure img')`）
- `underwater-writeup` 第二封面（多层波面）
- **commit**：`9d3eee47`、`b3086c0a`、`50dfdd12`

## Round 13 · 2026-12-28

- **Essay 003 上线**：`essay-gates.html`（《355 款游戏的验收闸门》）：三层闸门表、必须可复算、误报代价更高（带 one-more issue #4 的真事）、“数字要有出处”、闸门做不到的三件事
- `essays.html` 重写为三篇并列 + Queue 五条；`sitemap.xml` 加 `essay-gates.html`（8 条）
- **commit**：`eb2e37bb`、`42beebc5`

## Round 14 · 2026-12-28

- `essay-gates.html` 修两处洿留：`</h3>` → `</h2>`、`**闸门**` → `<b>闸门</b>`（线上复核残留格式标记 0）
- `gallery.html` 新增 Round 13–14 分组 3 张，图库 41 → **44 张**
- `projects.html` 重写：头部加“叠层抽展”宽图、导航补 `Essays` 与 `Gallery`、站点仓描术更新
- **commit**：`e97de5db`、`f3b16528`、`fb9e3c56`（台账 `dc47aebd`）
- **本轮生图 2 张**：`UqCacxRvqP`、`DducTCU4Yb`

## Round 15 · 2026-12-28

- `index.html` 重写：顶部加“Latest”条（Essay 003）、Essay 卡改成三篇并列、Gallery 卡不再写死“33 covers”（改成不依赖人的说法）
- `README.md`：新增 🧠 Essay 系列 一节（三篇表格 + 待写队列 + gallery 入口），顶部徽章补 `Essays` 与 `Gallery`
- **commit**：`7c92069a`、`fce1ae23`（台账 `49bcdd86`）
- **本轮生图 0 张**（按用户“图片适量”要求）

## Round 16 · 2026-12-28

**做了什么**

- **Essay 004 上线**：`essay-payoff.html`（《84 场报名，18 个名次》）
  - 把 84 看成三段曲线（前十场换流程 / 中段换手法 / 近二十场换判据），并写明“仅同类重复的场次收益归零”
  - 18 个名次是长尾而不是均值：第 7/190、前 10/469、最好前 3.7% 全部原样引用；并反过来说 66 场无名次并不等于失败
  - 三个报名判据（数据形态新不新 / 评分能否自己复算 / 做完能不能写成一篇文章）
  - 与 Essay 003 互链，末尾指回 `data-science-competitions` 与 issue #1
- `essays.html`：004 置顶为已发布（共四篇），Queue 去掉已写的这一条（5 → 4 条），JSON-LD `hasPart` 扩到四篇
- `sitemap.xml`：加 `essay-payoff.html`（现 9 条，今天改过的页加 `lastmod`，XML 已用 ElementTree 解析验证通过）

**为什么**

- 这是待办池第 5 条，也是账号里唯一一条能把“报名多、名次少”这件看似弱的事讲成方法论的题
- 全文只用了已发布事实：84 项拆分（Kaggle 72 / DrivenData 6 / 天池 1 / 和鲸 3 / 百度 1 / 云赛 1）、18 个名次、前 3.7%、Zindi 两项名次

**commit**：`6657f48a`（essay-payoff）、`9c673491`（essays）、`2b89cada`（sitemap）

**复核**：线上 `essay-payoff.html` 10022 bytes、`essays.html` 7442 bytes、sitemap 9 个 `<loc>` 且含 payoff

**本轮生图 1 张**：`RBWs9omT8i`（收益曲线）—— 按“图片适量”，只给新文章配了一张

## Round 17 · 2026-12-28

**开场遇到的事**

- 本轮开头 GitHub 连接器在运行时不可用：`tool_search` 连查五次都拿不到任何 GitHub 工具，直接调 `mcp__github_oauth__*` 与 `mcp__github__*` 均返回 not found。按约定没换渠道、没伪造 commit，先把两处改动在本地做好、逐项校验，等连接器恢复后一次推上。
- 恢复后逐条推：本轮的 commit 都来自“先在本地备好、再原样推入”的文件，不靠记忆重写。

**做了什么**

- `sitemap.xml`：给 `writing.html`、`gallery.html`、`essay-harness.html`、`essay-harness-cost.html` 补上 `2026-12-28` 的 `lastmod`（条目数仍为 9，未新增/未删除）
- `gallery.html`：新增「Round 16」分组，收入 Essay 004 首屏图 `RBWs9omT8i`，`<figure>` 44 → **45 张**；副标题图数仍由 `querySelectorAll('figure img')` 运行时计算，不写死
- `docs/optimization-log.md`：本条（Round 17）

**为什么**

- 图库落后于文章：Essay 004 已上线一周（同一轮内），图却不在图库里，图库就不成“视觉存档”
- sitemap 的 `lastmod` 是唯一能让爬虫知道“这页真的改过”的字段，比反复提交 changefreq 有用

**commit**：`e7088497`（sitemap）、`e265acaa`（gallery）、本轮台账

**复核**：把 commit sha 钉住的文件（`raw.githubusercontent.com/.../<sha>/gallery.html`）拉下来与本地副本 `diff`，**0 差异 / 12943 bytes**——这比“看字数对不对”可靠，以后大文件都这么验

**本轮生图 0 张**：用户已明确“图片适量、别疯狂放”，图库已有 47 张，这轮没有新页需要头图，就不生

---

## 图片底库（短链尾号，共 47 张）

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb` `9HJOe734Z8` `ypcIrUoDYu` `ZlHqk2R0nA` `wDy05oN9De` `v0HWjkDTVc` `G9RlvyIN62` `VqGllf98Cu` `95NNdAsUNQ` `OSimqCTQWe` `j3t1MtGkxM` `UqCacxRvqP` `DducTCU4Yb` `RBWs9omT8i`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。
> 同张图不在两处重复使用（图库是存档页，收录已经用过的图，属于例外且只存在这一处）。

---

## 待办池（从高到低）

1. `writing.html` 页头加一行指向 `essays.html`（大文件 24883 bytes，重推需脚本比对 66 条笔记）—— 本地已备好 `r17-writing-new.html`（25110 bytes，导航 + 页脚两处入口，66 条笔记 66→66 校验通过），下一轮直接推
2. `tianchi-sql-camp-notes` 第二张图（README 8301 bytes，需整篇重推）
3. 各仓 README 徽章风格不统一（可统一成 shields.io flat-square 同一套色）
4. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**，已连续 14 轮 blocked）
5. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认）
6. 新建一个“工具与技术栈”页面（`stack.html`），集中写写作管线 / 可复算门禁 / 竞赛工作流 / 图表生产，并从图库与 sitemap 接入

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- **图片适量**：已有 47 张，默认不再每轮生图；只有新页面真的需要一张头图才生，每轮最多 1 张
- 大文件（如 writing.html / index.html）重写后必须用脚本比对链接与数字，防止手滑改字
- 能在页面里算出来的数字（如图数）就用计算值或不写数字，不写死
- 写完就复核：`</h3>`、`**` 这类残留格式标记也要检查；XML 类文件用 XML 解析器验证，不只看字数
- **新定型**：push 完后用 commit sha 钉住的文件（raw 带 sha）拉下来与本地副本 `diff`，零差异才算写完；比看字节数可靠
- **断线预案**：连接器不可用时先在本地备好文件并校验，恢复后原样推；不换渠道、不伪造 commit
