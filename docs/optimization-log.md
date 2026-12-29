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

- **Essay 004 上线**：`essay-payoff.html`（《84 场报名，18 个名次》）（把 84 看成三段曲线、18 个名次是长尾、三个报名判据、与 003 互链）
- `essays.html`：004 置顶为已发布（共四篇），Queue 去掉已写的这一条（5 → 4 条），JSON-LD `hasPart` 扩到四篇
- `sitemap.xml`：加 `essay-payoff.html`（现 9 条，今天改过的页加 `lastmod`，已用 ElementTree 解析验证通过）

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

**commit**：`e7088497`（sitemap）、`e265acaa`（gallery）、`736f5a1a`（台账）

**复核**：把 commit sha 钉住的文件（`raw.githubusercontent.com/.../<sha>/gallery.html`）拉下来与本地副本 `diff`，**0 差异 / 12943 bytes**——这比“看字数对不对”可靠，以后大文件都这么验

**本轮生图 0 张**：用户已明确“图片适量、别疯狂放”，图库已有 47 张，这轮没有新页需要头图，就不生

## Round 18 · 2026-12-29

**做了什么**

- **新页 `stack.html` 上线**（工具与技术栈，10155 bytes）：写作 / 交付 / 竞赛 / 视觉四条流水线，每条配一个验收点；末尾单开一节把 121 张认证归位到“旁证”
  - 数字全用已发布口径：66 篇 × 8 系列、355 款 / 420 个 .ets / 12 语言 / v2.0.1、v2.1.0 目标 394 / 18 / 143、84 项报名拆分、18 个名次 / 前 3.7%、Zindi 第 7/190 与前 10/469、121 张认证
  - 三个内部互链：Essay 003（门禁误报）、Essay 004（三条报名判据）
- `writing.html`（首页写的“待办第 1 条”）终于补上：导航从 Home / Projects / Gallery 变成 **Home / Projects / Essays / Stack / Gallery**，页脚再补 `stack` 与 `gallery` 两行——66 条笔记 66→66、66 个 issue 链接 66→66，零改动
- `sitemap.xml`：加 `stack.html`（9 → **10 条**），全量 `lastmod` 推到 2026-12-29，ElementTree 解析通过

**为什么要这一页**

- 账号里一直缺一块“我是怎么做的”而不是“我做了什么”：projects 讲结果，essays 讲单点，写作页讲笔记
- 这页把四条线摆在一起后，一个陌生人能在三分钟内看出“这人的东西都有一个可回查的验收点”

**踩的坑（如实记）**

- 首次 `stack.html` 推送时手滑写了 3 个多余的 `</span>`（交付段三条 `li`），HTMLParser 报 3 处 mismatch，当即修正重推（`0192d044` → `75dd3b84`）。以后新页先本地 parser 跑一遍再推。
- `writing.html` 全量重推后与本地稿 `diff`，**唯一差异是故意新增的一行页脚 stack 链接**，其余字节完全一致（25223 bytes）——说明“先本地改、再照推”这条路对 25KB 大文件是可重复的。

**commit**：`0192d044`（stack 初版）、`75dd3b84`（stack 修正）、`cff56659`（writing 导航/页脚）、`cce31e28`（sitemap）、本轮台账

**本轮生图 2 张**（用户本轮明确“图片你定，想要多少要多少”）：

- `9bxIvAkZsE`：五个细线方框沿一条细线排开、最末一团薄荷绿光 → `stack.html` 首屏
- `wKkC2Ccyb1`：一条细线穿过四道细环、最后一环内壁亮着 → `stack.html` “四道关卡”内嵌

两张均已备份到本地 `covers/`（2047×1152）

## Round 19 · 2026-12-29

**做了什么**

- `index.html`（11891 → 12575 bytes）：导航补 `Stack`；首屏下方 Latest 条从 Essay 003 换成 **Essay 004**（并顺带提一句 stack 页）；Essays 卡从“Three essays so far / 5 more queued”改成“Four / 4”并补上 004 一行；末尾新增 `Stack` 一节（一张卡 + `kYh1F22DZ4`）
- `gallery.html`：导航补 `Stack`；新增「Round 18」分组，收入 `9bxIvAkZsE`、`wKkC2Ccyb1`，`<figure>` 45 → **47 张**
- `README.md`（11286 → 12112 bytes）：徽章行 `Essays-3 published` → `4 published`、新增 `Stack-4 pipelines`；仓库地图里站点仓描述改为“个人站点、写作索引、文章系列、图库与「四条流水线」”；新增 🧱 四条流水线 一节；Essay 系列标题“一个类比，三篇文章”→“四篇”并补 004 行

**为什么**

- 上一轮新页 `stack.html` 上线后，首页与 README 都还不知道它存在：一个页面没人指路等于没上；gallery 也落后一版
- 首页 Essays 卡还写着“三篇 / 还差五篇”，而 `essays.html` 已是四篇 / 差四篇——页内自相矛盾比少一张封面更伤可信度

**commit**：`72d0efec`（index）、`171be423`（gallery）、`1a702540`（README）

**复核**：三个文件都用 commit sha 钉住的 raw 拉回与本地稿 `diff` —— index 与 README 0 差异（12575 / 12112 bytes），gallery 唯一差异是副标题静态回退值 44 → 47（运行时仍由 JS 覆盖）

**本轮生图 1 张**：`kYh1F22DZ4`（三条细轨汇成一条亮线）→ 首页 `Stack` 卡；已备份到 `covers/`（2047×1152）

---

## Round 20 · 2026-12-29

**做了什么**

- `projects.html`（10643 → 11786 bytes）：导航补 `Stack`；新增 `Stack` 一节（一张宽图 + 一张卡片链回 `stack.html`）；站点仓描述补上 stack 页；页脚加一行页内链接
- `essays.html`（7442 → 7845 bytes）：导航补齐到 Home·Projects·Writing·Essays·Stack·Gallery·GitHub，并把 `aria-current` 标在 Essays 自己身上；页脚加页内链接行
- `404.html`（新建 4172 bytes）：不存在路径的兜底页，一张断线图 + 六个页面各一句用途，导航与主站一致，带 `robots: noindex`
- 两张新图各只落一处，没有复用旧图

**为什么**

- Round 19 把 stack 页接进了首页、图库、README，唯独 `projects.html` 这个“全部公开仓的索引”还看不见它——目录缺一页，等于这套流水线没有出处
- `essays.html` 的导航停在上一代五链（缺 Stack、也没有 aria-current）：在六个页面之间来回跳时，读者看不出自己站在哪
- 站点此前没有 404：错一个字符就落到 GitHub 默认的白底页，和全站暗色语言完全断裂

**commit**：`40466a69`（projects）、`3ec41009`（essays）、`0454f597`（404）

**复核**：三个文件都用 commit sha 钉住的 raw 拉回与本地稿 `diff` —— projects 0 差异（11786 bytes）；essays 唯一差异是一处 CSS 换行；404 唯一差异是一句中“练习 / 站点”改成“练习 / 栈与站点”（故意）。推前三个文件都跑过 `HTMLParser`，全部 `stack_left=[]`、`err=[]`

**本轮生图 2 张**

- `R7KprIbJxZ`：四根细电蓝管汇入一块薄板、板内透薄荷绿 → `projects.html` Stack 节
- `DDpi75bOYj`：一条电蓝细线半途断开、断口一小片薄荷绿光 → `404.html`

两张均已备份到本地 `covers/`（2048×1152）

---

## Round 21 · 2026-12-29

**做了什么**

- `map.html`（新建 10118 bytes）：全站地图。十二页排成一张清单，先给第一次来的人三条入口（Home / Projects / Writing），再给长文、流水线与图库的位置，末尾一张文件用途表；结构化数据用 CollectionPage + hasPart 六页；导航里 Map 自标 `aria-current`
- `gallery.html`（13493 → 14541 bytes）：补「Round 20」分组（`R7KprIbJxZ` / `DDpi75bOYj`）与「Round 21」分组（`BAWFhuzVU8` / `ANxJAVwBLj`），`<figure>` 47 → **51 张**；副标题静态回退值同步为 51（运行时仍由 JS 覆盖）
- `sitemap.xml`：加 `map.html`（10 → **11 条**），ElementTree 解析通过
- `index.html`（12575 → 12720 bytes）：Latest 条换成“新开一页 Map”；Elsewhere 卡首项加 `Map · 全站地图`

**为什么**

- 页面到十二张以后，导航条自己已经装不下（每页 6–11 个链），缺的是一条“从哪页开始读”的线；404 只能救撞墙的人，救不了站在门口的人
- 图库落后两轮：Round 20 的两张、Round 21 的两张都没进存档，存档页一旦落后就不再是存档
- 新页必须有入站链接，否则等于没上；首页 Latest 与 Elsewhere 是最短路径

**commit**：`7cadad81`（map）、`913b4fc3`（gallery）、`f2fb287a`（sitemap）、`7716e41b`（index）

**复核**：四个文件都用 commit sha 钉住的 raw 拉回与本地稿 `diff` —— map 0 差异（10118 bytes）、gallery 0 差异（14541 bytes）、index 0 差异（12720 bytes）；sitemap 用 ElementTree 数 `loc` = 11。map.html 推前跑过 `HTMLParser`：`err=[]`、`unclosed=[]`；图库推前同样 0 错，`<figure>` 51、`<h2>` 12

**本轮生图 2 张**

- `BAWFhuzVU8`：一面薄半透明卡阵墙、几格透薄荷绿 → `map.html` 首屏
- `ANxJAVwBLj`：几层薄片向右收束成一条亮线 → 图库「Round 21」组（下一轮落到 `tianchi-sql-camp-notes` 第二封面）

两张均已备份到本地 `covers/`（2048×1152）

---

## Round 22 · 2026-12-29

**做了什么**

- `tianchi-sql-camp-notes/README.md`（8301 → 8781 bytes）：末尾新增「十二天，收成一份笔记」一节，落 `ANxJAVwBLj` 作为第二封面；首封面、Task 01–06 全部原文与代码示例一字未动
- `map.html`（10118 → 12719 bytes）：新增「06 这十二页是怎么长出来的」——按轮次列九段落点（01–02 / 03–05 / 06–08 / 09–13 / 14–16 / 17–19 / 20 / 21 / 22），配一张时间线图 `5V6rHTroVS`，末尾指回台账；`description` 与 `og:description` 同步，多一条 `figure.inline` 样式
- `gallery.html`（14541 → 15200 bytes）：导航补 `Map`；新增「Round 22」分组（`5V6rHTroVS` / `RDpEFLXbj7`），`<figure>` 51 → **53 张**；Round 21 组 `ANxJAVwBLj` 的说明补上“现用作天池 SQL 笔记第二封面”

**为什么**

- 待办池第 1 条（天池第二封面）挂了整整两轮：图上一轮就生成了却没落，等于白生；一个仓只有一张头图，下面七千字正文全靠文字扛
- `map.html` 只讲“现在有什么”，不讲“怎么来的”。这十二页本身就是一轮一轮堆出来的，把落点按轮次写下来，新读者能看出这不是一次成型的站点，而是每次加一块的台账式施工
- 图库又落后一轮：Round 22 两张不在存档里；顺手把 `Map` 补进图库导航（图库是十二页里横跳最频繁的一页）

**commit**：`d668fc90`（tianchi）、`2edb6bb9`（map）、`3d7314a7`（gallery）

**复核**：三个文件都以 commit sha 钉住的 raw 拉回，与本地“在线上旧版上只做预期改动”构造的期望版 `diff` —— 天池 0 差异（8781 bytes，两张封面 CDN 链接各一处）；map 与推送前线上版 `diff` 只有故意新增的 06 节、一条样式与两处 description，`HTMLParser` `err=[]`、`unclosed=[]`、`<h2>` 6、`5V6rHTroVS` 1 处；gallery 差异只有 cnt 51→53、导航多一行 `Map`、一句说明补注与 Round 22 两条，`<figure>` 53、`<h2>` 13、0 错

**本轮生图 2 张**

- `5V6rHTroVS`：一条细横线、几十枚极细刻度、三四枚被薄荷绿点亮 → `map.html` 06 节
- `RDpEFLXbj7`：一段悬浮环带、内壁一段亮着，外面几道细弧作参照 → 图库「Round 22」组

两张均已备份到本地 `covers/`（2048×1152）

---

## Round 23

**做了什么**

1. `AWEsome639/README.md`（12112 → 13309，`9988462e`）：徽章行在 Gallery 后插入 `Map · 4 entries`（`12D6C4`，shields.io flat-square）；在仓库表与「正在做」之间新开一节「🗺 四个入口，随便挑一个」，配图 `sPJG9b6oEH`（一条电蓝主线分出几条岔路、末端收成薄荷绿光点），下面一张四行表把首页 / Map / Gallery / Stack 各自负责什么写清；顺手把 Essay 节末尾那句「（47 张）」改成「（53 张，按轮次分组）」。
2. `AWEsome639.github.io/404.html`（4172 → 4346，`34750cd0`）：导航补 `Map`；小标题「六个页面，都在」→「七个页面，都在」，页面清单补一行 Map（一句话：十二页一句话一页，另附一节它是怎么一轮轮长出来的）。
3. `projects.html`（11786 → 11845，`c61ef5ca`）：页头导航与页脚 Pages 行各补一个 `Map`。
4. `essays.html`（7845 → 7906，`d3c27f09`）：页头导航与页脚 Pages 行各补一个 `Map`。
5. `index.html`（12720 → 13147，`1de5e47c`）：导航（原本 11 链、确实没有 Map）补进 `Map`；`.latest` 整段改写成本轮这三件事；`.latest` 之后新增 `figure.strip` 放新图 `Eyt6UVKUTq`（七片薄片立在一条细线上、其中一片立起透薄荷绿），图注「十二个页面像这样排成一列：现在每一片的页头都带着 Map」。

**为什么**

待办池第 2 条（README 接入 map 与图库入口）是本轮主线：README 是账号真正的门面，它不指路，Map 页就永远只有从站点进来的人才看得到。第 1 条顺手做了 404 / projects / essays / 首页四个；`stack.html` 与 `writing.html` 还差一步，留给下一轮，避免同一轮把 25KB 的写作索引页反复重推。图数 47 → 53 不是改事实，是那句括注本来就过期两轮了——当时写的是生成时的数字，而图库现在是运行时自己数的。

**commit**

`9988462e`（README）· `34750cd0`（404）· `c61ef5ca`（projects）· `d3c27f09`（essays）· `1de5e47c`（index）

**复核**

- 四个 HTML 推前跑 `HTMLParser` 查标签配平：全部 `err=0 / unclosed=0`；README 与线上旧版 `diff`，只多出徽章一行、新节 17 行，改了一句括注。
- 推后按 commit sha 钉住 raw 逐个拉回 `diff`：README / 404 / essays / index 四份**零差异**；projects 只有一处 `<style>` 里 `.chip` 续行缩进被压平（11849 → 11845，少 4 个空格，CSS 语义无变化）。
- 本轮工具侧两个新坑：① `create_or_update_file` 的 `sha` 必须是 **40 位完整 SHA**，传 12 位前缀会被判 stale（报错里会回吐完整值，可直接用）；② `push_files` 与 `create_or_update_file` 都出现「外部供应商服务暂不可用」的间歇失败（README 1 次、projects 2 次），等 20–30 秒原样重推即成功，未换渠道、未伪造。

**本轮生图 2 张**

- `sPJG9b6oEH` — 一条细电蓝主线分出几条岔路，每条末端收成一个小巧薄荷绿光点（2048×1152）→ README「四个入口」节
- `Eyt6UVKUTq` — 七片极薄透明薄片等距立在一条细水平线上，其中一片立起、边缘向内透薄荷绿（2048×1152）→ index.html `.latest` 下方 `figure.strip`

---

## Round 24 · 2026-12-29

**做了什么**

1. `stack.html`（10155 → 10618，`404c74e4`）：页头导航与页脚各补一个 `Map`；末节「05 证照 · 只是旁证」之后新增一张 `figure.inline`，落新图 `xdPvhr3XUt`（一具极细线框天平，左盘叠着三片薄片、盘沿透薄荷绿光，右盘空着），图注「旁证也上秤：一边是厚厚的纸质证明，一边是空盘——只有一边沉下去，说明不了什么」。
2. `gallery.html`（15200 → 15835，`066134b0`）：新增「Round 23」分组，把 Round 23 生成、已落在 README 与首页的两张（`sPJG9b6oEH` / `Eyt6UVKUTq`）收进存档，`<figure>` 53 → **55**；副标题静态回退值 53 → 55（运行时仍由 JS 数）。
3. `AWEsome639/README.md`（13309 → 14036，`d11a57aa`）：在 Essay 系列与「找我」之间新开一节「🕒 每一小时，都在动」，把这条每小时跑一次的循环本身写出来（至少一个 commit、推完按 commit 短链拉回 `diff`、每轮记台账），配新图 `pf3ho43IlH`（一条封闭细环路悬浮，环上一枚小方块正走、方块所在一小段泛薄荷绿）；Essay 节末尾那句「（53 张）」改成「（55 张）」。
4. 台账本条。

**为什么**

待办池第 1 条只剩 `writing.html`（25KB，单独一轮做更稳），所以本轮先把 `stack.html` 补完——它是「四条流水线」那一页，读的人在页面之间横跳时最需要一张地图。第 2 条（图库补 Round 23）本可以更早做，但提前做会让 README 里刚写的「55 张」对不上，这一轮三个文件一起改，数字才对得上。README 那一节是这轮真正的新东西：这个账号的进度一直只写在台账里，门面上从来没交代过「它每隔一小时会自己动一下」——把循环写出来，比再堆一条数字更能解释这些页面为什么一直在变。

**commit**

`404c74e4`（stack）· `066134b0`（gallery）· `d11a57aa`（README）

**复核**

- 三个文件推前跑 `HTMLParser`：`err=0 / unclosed=0`；图库推后 `figure` 55、`<h2>` 14。
- 推后按 **commit sha** 钉住 raw 逐个拉回 `diff`：stack / gallery / README 三份**零差异**（10618 / 15835 / 14036 bytes）。
- 本轮摸到一个新坑并已验证：`raw.githubusercontent.com/<owner>/<repo>/<sha>/<path>` 里的 `<sha>` 必须是 **commit SHA**，拿 `git/trees` 返回的 **blob sha** 去拼会直接 404（三份文件同时返回 14 字节的 `404: Not Found`）。正确顺序是：先用 trees 接口拿 blob sha 供 `create_or_update_file` 用，推完再用返回的 commit sha 拉 raw 复核。
- 图片侧还试了三版「卡尺」构图（`Zr1EVzyVrb` / `xYUkU3A9FK` / `5EjoPHoaBt`），横置卡尺的轮廓太像枪械，全部弃用，改用天平——同一件事（「证明」能不能当证据）说得更准确，也不越过安全线。三张弃用的图没有落地、不进底库。

**本轮生图 2 张（落地）+ 3 张弃用**

- `xdPvhr3XUt` — 极细线框天平，左盘叠薄片、盘沿透薄荷绿，右盘空（2048×1152）→ `stack.html` 末节
- `pf3ho43IlH` — 一条封闭细环路悬浮，环上一枚小方块在走、方块处泛薄荷绿（2048×1152）→ README「每一小时，都在动」

两张均已备份到本地 `covers/`

---

## Round 25 · 2026-12-29

- `writing.html` 25223 → 25965（`42ac9b6a`）：nav 七链补成八链（Home / Projects / Essays / Stack / Gallery / **Map** / GitHub / How the numbers are defined），页脚补「全站地图」一行，CSS 补 `figure.inline` 与 `figcaption` 两条规则，第 07 节「证据边界」之后新增一张内嵌图 `HFddI65lom`（图注「线在左边是实的，越过那道刻线就只剩虚的」）
- `gallery.html` 15835 → 17104（`1be8c2e0`）：新增「Round 24」与「Round 25」两组，`<figure>` 55 → 59，静态回退 `<span id="cnt">` 55 → 59（运行时仍由 `querySelectorAll('figure img')` 覆盖）
- `README.md` 14036（`b78fb537`）：Essay 节末尾的图库括注 55 → 59 张
- 本文台账：新增本节、底库 60 → 62、待办池改写

为什么：待办池第 1、2 条在同一轮收口——`writing.html` 是最后一份没补 `Map` 的页面，图库又欠着 Round 24 那一组。两件都在同一轮做掉，图库与 README 里的数字才能一次对齐（55 → 59）。

**commit**：`dd6dba83`（误推占位符）、`42ac9b6a`、`1be8c2e0`、`b78fb537`，外加本条台账

**复核**：三份文件按 commit sha 拉回与本地副本 `diff`，全部零差异（25965 / 17104 / 14036 bytes）；`<span id="cnt">59</span>` 与 `<figure>` 59 条、`img` 59 条一致；`writing.html` 的 66 条笔记链接仍是 66，`class="num"` 计数未变。

**生图 2 张**：`HFddI65lom`（一条细线走到刻线处变虚，证「证据到哪儿为止」）已落 `writing.html` §07；`ejjJHxwAHc`（一级级细台阶向上，顶上一级亮）本轮只进图库存档，下一轮落进 `map.html` §06 轮次表旁。

**新坑（记下别再犯）**：`create_or_update_file` 没有「本地文件直传」通道，`content` 必须整篇内联。这一轮第一笔把占位字符串直接推了上去，25KB 正文被替换成 11 字节；发现后立刻整篇重推恢复（`42ac9b6a`），再靠 commit sha 拉回 `diff` 确认零差异。占位符、省略号、`…` 一律不能出现在 `content` 里。

## Round 26 · 2026-12-29

**做了什么**

1. `map.html`（12719 → 13632，`02c5fd3e`）：第 06 节轮次表补上 23 / 24 / 25 三行（分别对应「Map 接进各页」「stack 补旁证图」「writing 补最后一处 Map 并画证据边界」）；把上一轮只进图库、没落正文的台阶图 `ejjJHxwAHc` 落进这一节，并配上图注「一级一级往上，只有最上面那一级是亮的」；CSS 补 `figure.inline figcaption` 一条规则——这一页此前的内嵌图没有图注样式。
2. `index.html`（13147 → 13657，`cc9d942d`）：在 `Gallery` 与 `Elsewhere` 之间新增 `Map` 一节（一张卡 + 新图 `YIMkGKcRXC`：一本极薄的装订册，翻开的页边透薄荷绿），首页此前只在 Elsewhere 里给 Map 一行纯文字链；`.latest` 换成上一轮的两处改动（写作页的证据边界图、地图页轮次表）。
3. `README.md`（14036 → 14236，`a28ec5f0`）：🧱 四条流水线 一节补一张新图 `zywN9L4vuR`（四条细带并行向右、末端一起汇入一道窄窗，窗内透薄荷绿），此前这是 README 里唯一「只有字没有图」的大节；Essay 节末尾图库括注 59 → 61。
4. `gallery.html`（17104 → 17715，`a7dd60c0`）：新增「Round 26」分组（`YIMkGKcRXC` / `zywN9L4vuR`），`<figure>` 59 → **61**，静态回退 `<span id="cnt">` 同步 59 → 61。

**为什么**

第 1 条是待办池挂了整整一轮的那条：轮次表停在 22 行，站点又推了 23–25 三轮，索引比台账落后是最难看的落差；台阶图上一轮只存档、没落任何正文页，等于白生。第 2 条补的是首页的缺口——十二页里有一页（Map）在首页只剩一行纯文字，而其它每一页都有自己的卡和封面。第 3 条顺手把 README 里唯一没有配图的大节补齐。四处都不是新造内容，而是「已有的东西缺一块」：这次补的图和文字，全都在解释已经存在的东西。

**commit**：`02c5fd3e`（map）· `cc9d942d`（index）· `a28ec5f0`（README）· `a7dd60c0`（gallery），外加本条台账

**复核**

- 四个文件都按 **commit sha** 钉住 raw 拉回，与本地副本 `diff` 全部**零差异**（13632 / 13657 / 14236 / 17715 bytes）。
- `index.html` 推前跑 `HTMLParser`：`err=[]`、`unclosed=[]`；`gallery.html` 推后 `<figure>` 61、`<img>` 61、`<figcaption>` 61、`<h2>` 17，四数一致；`map.html` 含 `ejjJHxwAHc` 1 处、`<h2>` 仍 6。
- 本轮未动任何已发布数字与外链；只新增内容与样式。

**生图 2 张**

- `YIMkGKcRXC` — 薄装订册悬浮，书脊由细线串起几十片半透明薄页，页边对齐成刻度、一小段透薄荷绿（2048×1152）→ 首页 `Map` 卡
- `zywN9L4vuR` — 四条极细电蓝流水带并行向右，一起汇入一道竖直窄窗，窗内泛薄荷绿（2048×1152）→ README「四条流水线」节

两张均已备份到本地 `covers/`

## Round 27

**2026-12-29 · 4 个有效 commit + 1 个误推提交 · 生图 2 张**

**做了什么**

1. `README.md`（14236 → 14463，`c965dcc7`）：🧰 会用 一节补一张工具槽位图 `5uw3J5k2pd`——此前这是 README 正文里最后一块没有配图的地方；顺手把 Essay 段的图库括注 61 改到 63。
2. `stack.html`（10618 → 10977，`481d7e73`）：02 交付 一节后补门禁通道图 `oECSlVU40W`（二十来道细栏杆，只有一小段亮着），并把 `figure.inline figcaption` 的样式规则补齐——这一页此前只有通配的 `figcaption{}`，内嵌图注没有专属字号与内距，和 `writing.html` / `map.html` 不同构。
3. `gallery.html`（17715 → 18346，`3b9c7033`）：新增 Round 27 组两张，`<figure>` 61 → **63**，`cnt` 同步 63。
4. `map.html`（13632 → 14064，`4dc202b1`）：第 06 节轮次表补 26、27 两行——这张表是站内唯一按轮次记账的地方，落后就等于索引失修。

**为什么**

前两条补的是同一类缺口：正文写得清楚，但边上没有一张图让人三秒看出「这一节在讲什么形状的东西」。README 的「会用」是全篇最后一块空白；stack 的「交付」是四条流水线里唯一没配图的一条。第 3 条是存档跟上本轮。第 4 条让轮次表不再落后。

**复核**

- 四个文件都按 **commit sha** 钉住 raw 拉回，与本地副本 `diff` 全部**零差异**（14463 / 10977 / 18346 / 14064 bytes）。
- 三个页面推前都跑了 `HTMLParser`：`err=[]`、`unclosed=[]`；`gallery.html` 推后 `<figure>` 63、`<img>` 63、`<figcaption>` 63、`<h2>` 18 四数一致。
- 本轮未动任何已发布数字与外链；只新增图片、图注与样式。

**手误（与 R25 同一类，再记一次）**

第一次推 README 时 `content` 传成了占位符 `@PLACEHOLDER`，多出一个 12 字节的坏提交 `eb3504df`；紧接着用新 blob sha 重推真内容补上（`c965dcc7`）。GitHub 侧删不掉历史提交，只能留在台账里记账。规矩补一条：**`content` 必须是逐字正文，点提交前先自查一眼有没有占位符**。

**生图 2 张**

- `5uw3J5k2pd` — 等轴测薄基板上开一排工具槽位，槽里插着极简几何线稿工具（细直尺、圆规、圆环、方板、线团），其中一格透薄荷绿柔光（2048×1152）→ README「🧰 会用」
- `oECSlVU40W` — 一条极长的门禁通道向纵深延伸，二十余道等距细栏杆，靠右一小段透薄荷绿（2048×1152）→ stack「02 交付」

两张均已备份到本地 `covers/`

## Round 28 · 2026-12-29

**2026-12-29 · 4 个 commit · 生图 2 张 · 新开一页**

**做了什么**

1. **新页 `repos.html` 上线**（0 → 11659 bytes，`8aed5650`）：仓库地图。首屏一句「十三个公开仓，一仓一行」，导航九链（Repos 自标 `aria-current`），首屏图 `PyBTV3Z6yL`（十三片薄板立在一根细线上，一片透薄荷绿）；§01 一张十三行表（十三个公开仓，每行「仓库名 + 一句话」，按「最先想让人点哪个」排序）；§02「这张表怎么读」把十三行归成四类（交付 / 研究 / 写作与图件 / 站点与声明），内嵌图 `gTLsNt8lYr`（等轴测十三格档案格，一格透光）+ 图注；§03「三条只读约定」（业务代码不动 / 数字只从公开记录抄 / 图只热链不入库）。带 OG、canonical、favicon 与 `CollectionPage` JSON-LD。
2. `sitemap.xml`（2021 → 2192 bytes，`40cbba15`）：加 `repos.html`，11 → **12 个 loc**，`lastmod` 2026-12-29。
3. `index.html`（13657 → 13770 bytes，`b112f1cb`）：导航在 Map 后插入 `Repos`；`.latest` 整段改写为「新页上线」（顺手把轮次表数字从 25 更新到 28）；Elsewhere 首位放 `Repos · 仓库地图`。
4. `map.html`（14064 → 14412 bytes，`8c475a84`）：h1「十二页，一句话一页」→「十三页，一句话一页」，`description` / `og:description` / §03 那句「页面到十二页之后」同步改成十三；§05 页面清单补 `repos.html` 一行；导航补 `Repos`；§06 标题与轮次表补第 28 行；顺手把第 26 行那句「首页十二页里最后一页」改成「首页页面卡里最后一页」（十二页口径已过时）。

**为什么**

待办池第 1 条挂了整整十轮。站点十三个页面讲的全是「我做了什么」，没有一页回答「这些仓在哪、哪一个是主线」；README 里那张仓库地图是给进了 GitHub 首页的人看的，站点上却没有对应的一页。这一轮把它补齐，同时把「十二页」这个口径一次性对齐——只加页不改口径，`map.html` 的 h1 会当场说谎。

**复核**

- 四份文件都按 **commit sha** 钉住 raw 拉回与本地副本 `diff`：repos / sitemap / index / map 全部**零差异**（11659 / 2192 / 13770 / 14412 bytes）。
- `repos.html` 推前跑 `HTMLParser`：`err=[]`、`unclosed=[]`；`github.com/AWEsome639/` 出现 **13 处**、`<tr>` 14（1 表头 + 13 行）、`<img>` 2。
- `map.html` 推前与线上旧版逐行 `difflib` 核对，差异只有预期的 8 处（三处「十三页」、导航一行、清单一行、轮次表一行、h2 一处、一处历史描述）。
- 两张图的短链用 GET + 浏览器 UA 验证仍可 302 到签名 CDN；两张各只出现一处（均在新页）。

**未完成（如实记）**

`gallery.html` 的「Round 28」分组本轮没做：这一页 18KB 级、整篇重推成本高，留到下一轮与 `Repos` 导航补齐一起做。`stack` / `writing` / `projects` / `essays` / `404` 五页的导航也还没有 `Repos`。

**生图 2 张**

- `PyBTV3Z6yL` — 十三片极薄半透明竖板等距立在一根细水平线上，板面只留电蓝边线，从左数第九片边缘与底部透薄荷绿柔光（2048×1152）→ `repos.html` 首屏
- `gTLsNt8lYr` — 俯视等轴测的十三格细线档案格沿斜线排开，其中一格内部透薄荷绿、有细光线从格口斜射而出（2048×1152）→ `repos.html` §02 内嵌图

两张均已备份到本地 `covers/`（现共 68 张）

## Round 29 · 2026-12-29

**2026-12-29 · 3 个 commit · 生图 2 张**

**做了什么**

1. `README.md`（14463 → 14882 bytes，`f48c181e`）：`🗺 四个入口，随便挑一个` → `五个入口`，表里在首页与 Map 之间插入 `Repos · 仓库地图` 一行；Map 那行口径从「十二页」改「十三页」；节末落新图 `R5t5Vx1xxW`（薄托盘上五道平行窄口、一道内壁透光），与原图 `sPJG9b6oEH`（主线分出岔路）分工——一张讲「有岔路」，一张讲「五个口子」。
2. `404.html`（4346 → 5419 bytes，`60470602`）：nav 在 Map 与 GitHub 之间补 `Repos`；小标题「七个页面，都在」→「每一页，都在」（把会过期的页数从标题里拿掉）；清单 7 → 12 行（补 `Repos` 与四篇 Essay，各一句）；Map 行口径改十三页；新增图 `7ySqgfuT6S`（断口上方绕一个弧、再接回同一条主线）+ 图注；CSS 补 `figure.banner figcaption`。

**为什么**

待办池第 2 条：README 的「四个入口」是 Round 23 定的口径，Round 28 新开 `repos.html` 之后它已经不完整——门面不指路，新页就只有从站点里绕进来的人才找得到。404 更直接：它自称「七个页面，都在」，而站点实际已是十二个正文页再加这一页兜底，兜底页最不该说谎。改成「每一页，都在」而不写数字，是把这类必然过期的口径从页面里拿掉，而不是每轮再追一次。

**复核**

- `README.md` 推前与线上旧版 `difflib` 逐行核对，差异只在这一节的替换与新增；推后按 **commit sha**（`f48c181e`）拉回 raw 与本地副本 `diff`：正文零差异，唯一差别是服务端吞掉了文件末尾那一个换行（14883 → 14882 bytes），已把本地副本对齐成 14882 再验，`diff` 为空。
- `404.html` 推前跑 `HTMLParser`：`err=[]`、`unclosed=[]`；`<li>` **12** 条、`<img>` 2、nav 9 链；推后按 sha（`60470602`）拉回 `diff` 零差异（5419 bytes）。
- 两张新图各只出现一处（README / 404），未与旧图复用；均 2048×1152，PNG 头校验通过。

**未完成（如实记）**

`gallery.html` 仍未补档。本轮前统计：底库 68 个尾号里有 **5 个不在图库**（`95NNdAsUNQ` / `DducTCU4Yb` / `kYh1F22DZ4` 三张早先漏收，`PyBTV3Z6yL` / `gTLsNt8lYr` 两张 Round 28 新增），加上本轮两张共 7 张待补，`<figure>` 63 → 70。另 `stack` / `writing` / `projects` / `essays` 四页导航仍无 `Repos`（`404` 本轮已补）。两件都留到下一轮：`gallery.html` 是 20KB 级整篇重推，与四个页面挤同一轮会超出单轮预算。

**生图 2 张**

- `R5t5Vx1xxW` — 俯视等轴测一只极薄托盘，盘面开五道彼此平行的细窄长口，左数第二道整条内壁透薄荷绿柔光、光沿口缘溢出并在盘面投下极淡体积光晕（2048×1152）→ `README.md`「五个入口」节
- `7ySqgfuT6S` — 一条极细电蓝水平线在中段干净断开，断口上方一道弧线绕过去再接回主线、右端一块极薄竖片内壁透薄荷绿（2048×1152）→ `404.html`

两张均已备份到本地 `covers/`（现共 70 张）

## Round 30 · 2026-12-29

**2026-12-29 · 2 个 commit · 生图 2 张 · 图库补齐 + 首页口径**

**做了什么**

1. `gallery.html`（18346 → 21180 bytes，`713b811d`）：`<figure>` 63 → **72**。把待办池里挂了两轮的七张一次补齐——`95NNdAsUNQ` / `DducTCU4Yb` / `kYh1F22DZ4` 三张早先漏收的、`PyBTV3Z6yL` / `gTLsNt8lYr` 两张 Round 28 的、`R5t5Vx1xxW` / `7ySqgfuT6S` 两张 Round 29 的，分三块成组（「补档 · 早先漏收的三张」+「Round 28」+「Round 29」）；nav 补 `Repos`（七链 → 八链）；头部计数 70 → 72（页面里的 JS 仍按实际 `figure img` 数量覆盖）；末尾新增「Round 30」组两张。
2. `index.html`（13770 → 13809 bytes，`ff93fda7`）：`figure.strip` 图注「十二个页面」→「十三个页面」、Map 卡正文 `Twelve pages` → `Thirteen pages`、`.latest` 整段改写（图库补到 72 张、Repos 入口已铺开、轮次表长到第 30 轮）。

**为什么**

图库这一页的全部职责就是「一张不落」，漏收是它唯一的 bug——七张图早就挂在各页面上，却没进存档。首页那两处「十二页」是 Round 28 开新页时漏掉的尾巴：同一个口径在一站里说两遍，早晚会被自己撞见。

**复核**

- 两份文件推前都在本地跑 `HTMLParser`：`err=[]`、`unclosed=[]`；gallery `<figure>` **72**、`<img>` **72**、`<h2>` **22**、`href="repos.html"` 1 处。
- 推后按 **commit sha** 拉回 raw 与本地副本 `diff`：`gallery.html`、`index.html` 均**零差异**（21180 / 13809 bytes），服务端回报的 blob sha 与本地 `git hash-object` 逐字一致（`6d7a5826` / `7e0eeae1`）。
- 线上页面在 Pages 重建窗口（20–60 秒，偶发 503）后复核。

**未完成（如实记）**

- `stack` / `writing` / `projects` / `essays` 四页的 nav 与页脚仍无 `Repos`
- README 里还留着两处旧口径：徽章行 `Map-4 entries`、Essay 段括注「63 张」（图库现 72）
- `map.html` 的轮次表还没补第 29、30 两行——而本轮 `index.html` 的 `.latest` 已经写了「长到第 30 轮」，下一轮必须把这处补上，否则又是一句空话

**生图 2 张**

- `U8LH9powUe` — 俯视等轴测一块极薄长板，板面一条贯穿长槽里等距嵌着十来片薄片，靠右一处空槽刚补上一片、接缝处透薄荷绿柔光（2048×1152）→ `gallery.html`「Round 30」
- `I90gdcvDjz` — 一条水平细基准线上等距立着十三枚高度严格齐平的极细刻线，中间偏右一枚被一束自上而下的薄荷绿光点到（2048×1152）→ `gallery.html`「Round 30」

两张均已备份到本地 `covers/`（现共 72 张）

## 图片底库（短链尾号，共 72 张）

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb` `9HJOe734Z8` `ypcIrUoDYu` `ZlHqk2R0nA` `wDy05oN9De` `v0HWjkDTVc` `G9RlvyIN62` `VqGllf98Cu` `95NNdAsUNQ` `OSimqCTQWe` `j3t1MtGkxM` `UqCacxRvqP` `DducTCU4Yb` `RBWs9omT8i` `9bxIvAkZsE` `wKkC2Ccyb1` `kYh1F22DZ4` `R7KprIbJxZ` `DDpi75bOYj` `BAWFhuzVU8` `ANxJAVwBLj` `5V6rHTroVS` `RDpEFLXbj7` `sPJG9b6oEH` `Eyt6UVKUTq` `xdPvhr3XUt` `pf3ho43IlH` `HFddI65lom` `ejjJHxwAHc` `YIMkGKcRXC` `zywN9L4vuR` `5uw3J5k2pd` `oECSlVU40W` `PyBTV3Z6yL` `gTLsNt8lYr` `R5t5Vx1xxW` `7ySqgfuT6S` `U8LH9powUe` `I90gdcvDjz`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。
> 同张图不在两处重复使用（图库是存档页，收录已经用过的图，属于例外且只存在这一处）。

---

## 待办池（从高到低）

1. `Repos` 接进剩余四页（`stack` / `writing` / `projects` / `essays` 的 nav 与页脚）；`404`（R29）、`index` / `map` / `repos` / `gallery`（R28–R30）已到位
2. README 两处旧口径收尾：徽章行 `Map-4 entries`、Essay 段括注「63 张」（`gallery.html` 已到 72）
3. 各仓 README 徽章风格不统一（统一成 shields.io flat-square 同一套色板：`2C5BFF` / `12D6C4`）
4. 台账越写越长（现 40KB 级），每轮整篇重推已经吃掉单轮预算的大半；可考虑把 Round 1–17 拆到 `docs/optimization-log-archive.md`，主台账只留最近十轮 + 底库 + 待办池 + 约束
5. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**，已连续 26 轮 blocked）
6. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认，用户未表态）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- **图片按页面需要决定**（用户 2026-12-29 明确「图片你定，想要多少要多少」）：可以多生，但一张图只出现在一个位置；新页默认一张首屏 + （可选）一张内嵌
- 大文件（如 writing.html / index.html）重写后必须用脚本比对链接与数字，防止手滑改字
- 能在页面里算出来的数字（如图数）就用计算值或不写数字，不写死
- 写完就复核：`</h3>`、`**` 这类残留格式标记也要检查；新页/大页先本地跑 HTMLParser，再推
- **定型**：push 完后用 commit sha 钉住的文件（raw 带 sha）拉下来与本地副本 `diff`，零差异（或差异全是故意新增）才算写完
- **断线预案**：连接器不可用时先在本地备好文件并校验，恢复后原样推；不换渠道、不伪造 commit
- **占位符禁令**：`create_or_update_file` 的 `content` 里绝不能出现 `@PLACEHOLDER` 之类占位串；R25、R27 两次坏提交都出在这里
- **新页先定口径**：新增一页时，同一轮必须把散在各处的「N 页」口径（`map.html` h1 / description、`404.html` 页面数、README 入口表）一次对齐，否则页面自己互相打脸
