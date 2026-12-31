# GitHub 优化台账

每一轮都真实动一下，做完记一笔：改了什么、为什么、commit、消耗了多少图。

> Round 1–23 已归档到 [`docs/optimization-log-archive.md`](optimization-log-archive.md)（2026-12-29 拆分：那份台账已到 44KB，每轮整篇重推吃掉单轮预算的大半；主台账只留最近几轮 + 底库 + 待办池 + 约束）。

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

## Round 31 · 2026-12-29

**2026-12-29 · 5 个页面 commit + 1 个台账拆分 commit · 生图 2 张 · 索引页不再自己欠账**

**做了什么**

1. `map.html`（14412 → 15399 bytes，`9bab8497`）：§06 轮次表补 **29 / 30 / 31 三行**（29「四个入口长成五个」、30「图库补齐到 72 张」、31「Repos 接进剩下四页」）；表后（「想看更细的」那句之后）落新图 `I8tY2lCGrF`（一根细导轨上三十来片薄片，最右三片透薄荷绿）+ 图注「导轨上一片都不能少；最右三片是刚插进去的第 29、30、31 轮」；页脚补 `仓库地图` 一行。
2. `writing.html`（25965 → 26395 bytes，`f2fbfc0e`）：nav 八链补成九链（Home / Projects / Essays / Stack / Gallery / Map / **Repos** / GitHub / How the numbers are defined），页脚补「仓库地图」；索引说明卡之后新增内嵌图 `MhuLvdzyXa`（八列卡片叠成一面索引墙，一列靠上一张透薄荷绿）+ 图注「八列，六十六条，一条不多一条不少」。66 条笔记链接与 `class="num"` 66 均未变。
3. `stack.html`（10977 → 11082 bytes，`d7cbda85`）：nav 与页脚各补 `Repos`。
4. `projects.html`（11845 → 11916 bytes，`c61a02de`）：nav 补 `Repos`，页脚 Pages 行补 `repos`。
5. `essays.html`（7906 → 7975 bytes，`c74c2dbf`）：nav 补 `Repos`，页脚 Pages 行补 `repos`。
6. `docs/optimization-log-archive.md`（新建 20610 bytes，`790cee6b`）：把 Round 1–23 原文拆出去，`docs/optimization-log.md` 只留 Round 24 起 + 底库 + 待办池 + 约束，两边互相指路。

**为什么**

上一轮首页 `.latest` 写下「轮次表也跟着长到第 30 轮」，而 `map.html` 的表停在 28——索引页自己欠两轮账，这比任何视觉瑕疵都难看，所以本轮先把它补到 31。`Repos` 是同一类欠账：`repos.html` 上线三轮，却只有首页 / map / repos / gallery / 404 知道它；一个页面只有一半路能走进去，等于半页。台账拆分是成本问题：44KB 每轮整篇重推，单轮预算被吃掉大半，拆开后主台账只剩 20KB 级。

**复核**

- 五个页面推前都在本地跑 `HTMLParser`：`err=[]`、`unclosed=[]`；`writing.html` 的 `class="num"` 仍 66；`map.html` `<tr>` 40、`<img>` 4 且 `I8tY2lCGrF` 只出现 1 处。
- 推后按**各自 commit sha** 拉回 raw 与本地副本 `diff`：map / writing / stack / projects / essays 五份**零差异**（15399 / 26395 / 11082 / 11916 / 7975 bytes）。
- 存档文件拉回后与「原文 Round 1–23」逐字比对：除我加的三行表头说明外零差异（20610 bytes）。
- 两张新图 GET + 浏览器 UA 验证可 302 到签名 CDN，PNG 头校验通过（2551479 / 2299641 bytes 的是上一轮两张；本轮 2048×1152）。

**未完成（如实记）**

- `index.html` 的 `.latest` 还写着「现在 72 张，按轮次分组」，图库本轮没补 Round 31 组，所以 72 这个数还是对的；但下一轮图库一收这两张图（74 张），首页那句话就得同步改
- README 里两处旧口径（徽章 `Map-4 entries`、Essay 段「63 张」）仍在
- `map.html` §05 页面清单是 11 行，四篇 Essay 由 `essays.html` 一行代表，没有逐页列出——是否拆成逐页，待定

**生图 2 张**

- `I8tY2lCGrF` — 俯视等轴测：一根极细电蓝水平导轨上等距嵌着三十一片极薄半透明竖片，最右三片刚插到位、边缘与底部透薄荷绿柔光（2048×1152）→ `map.html` §06
- `MhuLvdzyXa` — 正面平视：八列极薄卡片叠成一面索引墙，一列靠上的一张边缘透薄荷绿，其余只用细电蓝轮廓线（2048×1152）→ `writing.html` 索引说明卡之后

两张均已备份到本地 `covers/`（现共 74 张）

## Round 32 · 2026-12-29

**2026-12-29 · 3 个 commit · 生图 2 张 · 图库与 README 两处旧口径一起收尾**

**做了什么**

1. `gallery.html`（21180 → 21892 bytes，`4cedd009`）：新增「Round 31」组两张（`I8tY2lCGrF` / `MhuLvdzyXa`），`<figure>` 72 → **74**，静态回退 `<span id="cnt">74</span>`，`<h2>` 22 → 23。
2. `index.html`（13809 → 13871 bytes，`7f07e6e4`）：`.latest` 整段改写——图库收完第 31 轮、74 张；Map 轮次表到第 31 行；Repos 入口铺满全站；并点出「认证与数字两节第一次有配图」。
3. `README.md`（14882 → 15749 bytes，`f9143fc8`）：徽章行 `Map-4%20entries` → `Map-13%20pages`（口径从「4 个条目」换成「十三页」，与 `map.html` 的 h1 一致）；Essay 段图库括注「63 张」→「74 张」；🎓 认证与课程 节补图 `TQUcrzVJt9`（一座细线收纳架、几十片薄片，三四片下缘透光）+ 一句「架子上亮着的几片，就是今年确实动手练过的那几门」；📊 一些数字 表补一行「每小时在跑的东西」，表后补图 `OYdGLvwUi6`（一整片细格阵里十来格亮着）与一句「上面这些数就是这么来的」。

**为什么**

待办池第 1、2 条一起收口。图库的职责是「一张不落」，而首页 `.latest` 一旦与图库数字打架，就是自证失职，所以两个文件必须同轮改。README 那两处旧口径都是同一类毛病：一句话里嵌了个会过期的数——徽章写 `4 entries`，Map 页却早就是十三页清单；Essay 段写 63 张，图库已经 74。改成结构性表述（十三页 / 74 张）之后，下一次新页上线时不会再出现第三个版本的数字。两张新图补的是 README 里最后两个纯文字大节：认证与数字都是光秃秃的表，读者要往下滚很久才看见第一张图。

**复核**

- 三个文件推前都过一遍：gallery `<figure>` 74 / `<img>` 74 / `<h2>` 23；index 与 README 的关键串计数各 1（`Map-13%20pages`、`（74 张，按轮次分组）`、两个新图尾号各 1 处）。
- 推后按**各自 commit sha** 拉回 raw `diff`：gallery、index **零差异**；README 只有两处空白差异（服务端吞掉一行空行、又在文件末尾补一个换行，字节数都是 15749），已把本地副本对齐成服务端版本。
- 两张新图 GET + 浏览器 UA 可 302 到签名 CDN，PNG 头校验通过（2663294 / 2848101 bytes）。

**未完成（如实记）**

- 四篇 `essay-*.html` 的 nav 里没有 `Repos`：`essays.html` 有，点进具体一篇就断了——这是 Round 31「Repos 铺满全站」留下的最后一处缺口，已进待办池第 1 条
- `map.html` §05 页面清单仍是 11 行（四篇 essay 由 `essays.html` 一行代表），是否拆成 15 行待定

**生图 2 张**

- `TQUcrzVJt9` — 一面极简细线收纳架，几十片半透明方形薄片等距插在架上，每片只有一道极细电蓝边线，其中三四片的下缘与接缝透薄荷绿柔光，左上斜落一道柔和体积光（2048×1152）→ README「🎓 认证与课程」
- `OYdGLvwUi6` — 一块极薄水平透明基板，板面是密密麻麻的细小方格阵，其中十来格点亮成薄荷绿、亮度不一，右上掠过一道柔和体积光（2048×1152）→ README「📊 一些数字」

两张均已备份到本地 `covers/`（现共 76 张）

## Round 33 · 2026-12-29

**2026-12-29 · 3 个 commit · 生图 3 张 · 四篇 Essay 的导航一次接通**

**做了什么**

1. `essay-harness-cost.html` + `essay-gates.html`（9893 → 10536 / 9618 → 10250 bytes，`b5e43c89`）：两页 nav 从 5 链扩到 10 / 11 链（Home / Projects / Writing / Essays / Essay 001–004 互链 / Stack / Gallery / Map / Repos / GitHub），页脚补「十三个公开仓，一仓一行」；Essay 002 第「二、四个旋钮」节末补图 `VoqsTAGmyR`，Essay 003 第「四、数字要有出处」节末补图 `1OZB8S6Oc0`；顺手修两处写坏的标签——`<b>对评测过拟合。</h3>` 改回 `</b>`、表头 `<th>成本</td>` 改回 `</th>`（这两处从 Round 18 就挂着，`HTMLParser` 一直报一个多余的 `</h3>`，之前几轮都没人管）。
2. `essay-payoff.html`（10022 → 10771 bytes，`d52e1408`）：nav 从 4 链扩到 12 链，「二、18 个名次是长尾」节末补图 `KVwhtNDXdR`，页脚补仓库入口。
3. `essay-harness.html`（12181 → 12591 bytes，`57cdf470`）：nav 从 5 链扩到 13 链（保留原有的 `Issue #1` 与 `shihai-harness` 页脚行，没有拆掉旧入口），页脚补仓库入口。

**为什么**

待办池第 1 条就是它：`essays.html` 有 `Repos`，四篇正文里却是 0 处——从索引点进任何一篇，仓库地图、全站地图、Stack 三个入口同时消失，这是全站最后一块「只有一半路能走进去」的地方。四篇一起改，还顺手把四篇之间的互链铺平：以前每篇只链前一篇，读 Essay 001 的人找不到 002 之后的任何一篇。三张新图都落在正文节末而不是页首：这两页的页首已经有图，再堆一张会变成画廊；而「四个旋钮」「三层闸门」「长尾」这三个说法，本来就是一眼能看懂的图形。修那两处坏标签是同一个道理——页面里明明有个 `</h3>` 无处安放，之前的轮次都当没看见，这类小疮会一直在 `HTMLParser` 里闪。

**复核**

- 四份文件推后按**各自 commit sha** 拉回 raw 逐项数：`repos.html` 各 2 处；nav 链接数 harness 13 / cost 10 / gates 11 / payoff 12；`<figure>` harness 1 / cost 2 / gates 3 / payoff 2；`HTMLParser` 在四页均 `err=[]`、`unclosed=[]`（gates 页里那两条 `code` 报错是我自己检查脚本把 `<code>` 排除了行内标签造成的假阳性，页面本身正常）；`</h3>` 与 `<th>…</td>` 两处坏标签已为 0。
- 线上 Pages 在重建窗口后逐个 GET：`essay-gates.html` 10250、`essay-payoff.html` 10771 直接 200；`essay-harness.html` / `essay-harness-cost.html` 首次命中 503（91 字节错误页），重试后 200。
- 三张新图均 2048×1152，PNG 头校验通过（待本轮末尾统一备份进 `covers/`）。

**未完成（如实记）**

`gallery.html` 欠两轮：Round 32 的两张（`TQUcrzVJt9` / `OYdGLvwUi6`）与 Round 33 的三张（`VoqsTAGmyR` / `KVwhtNDXdR` / `1OZB8S6Oc0`），共 **5 张**待归档，`<figure>` 74 → 79。图库是 21KB 级整篇重推，和四篇 Essay 挤同一轮会超出单轮预算，下一轮单独做，并与 `index.html` 的 `.latest` 同轮改——不然首页又会写「74 张」。

**生图 3 张**

- `VoqsTAGmyR` — 一块极薄半透明水平面板悬在暗场，板面沿一条直线立着四枚极简细线旋钮（薄圆盘 + 一道极细刻度弧），从左数第四枚内部透薄荷绿柔光（2048×1152）→ `essay-harness-cost.html` §二
- `KVwhtNDXdR` — 一条极细水平基准线横贯画面，线上密布上百枚极淡短刻线，右侧十来枚明显更高、顶端与边缘透薄荷绿、亮度不一（2048×1152）→ `essay-payoff.html` §二
- `1OZB8S6Oc0` — 三层极薄半透明矩形框由外向内等距嵌套，每层只留一道极细电蓝框线，最内一层内壁透薄荷绿柔光（2048×1152）→ `essay-gates.html` §四

三张均已备份到本地 `covers/`（现共 79 张）

## Round 34 · 2026-12-29

**改了什么**

- `gallery.html`（`0984f9e7`，21892 → 23904 bytes）：一次补进第 32 轮 2 张（README 认证与课程、一些数字）、第 33 轮 3 张（Essay 002 四个旋钮、Essay 004 长尾、Essay 003 闸门），`<figure>` 74 → 79；页首首次加了一张封面（`9cqLWYAr0c`），`<figure>` 79 → 80。静态计数（`<span id="cnt">` 与 `.sub` 里的数字）同步改成 80——原来写死 74，只靠脚本覆盖。
- `index.html`（`7e99f604`，13871 → 13889 bytes）：`.latest` 从「收完第 31 轮、74 张」改成「第 32、33 两轮一次收完、80 张、页首也有了封面」，并把四篇长文页头互链写进去；`figure.strip` 图注从「都带着 Map」改成「都带着 Map 与 Repos」——R31 把 Repos 铺进各页之后，这句就落后了。

**为什么**

待办池第 1 条欠了两轮：图库从 R31 之后没再收新图，首页却一直说 74 张，两处口径对不上。这一轮把欠账一次收干净，同时让图库自己也有封面，不再是从第一个 `<h2>` 直接开始——一个存档页连自己的封面都欠着，说不过去。

**本轮生图**

- `9cqLWYAr0c` — 一整面极薄玻璃方片按列排成档案墙，一列末段几片边缘与接缝透薄荷绿（→ `gallery.html` 页首封面）
- `HE2mJnK4k0` — 一条极细电蓝横轴上数十枚刻线，右端三枚明显更高、顶端透光（→ 已生成待用，下轮随 `map.html` §06 落地）

**踩到的坑**

`gallery.html` 的图数一直是两套数：脚本按 `figure img` 实时计数，静态那处却停在 74。这类「改了但页面不显示」的位置，改图数时必须连静态值一起改，否则无脚本时看到的是旧数。

## Round 35 · 2026-12-29

**改了什么**

- `map.html`（`671f1f86`，15399 → 16439 bytes）：§06 轮次表 18 → 22 行，补上第 32、33、34、35 四行；顺手修一处口径错字——第 32 行原写「到七十六张」，实际那一轮到 74 张；`I8tY2lCGrF` 的图注从「最右三片是第 29、30、31 轮」改成「最右三片，是最近三片」，不再随轮次过期；§06 末尾落进 `HE2mJnK4k0`（横轴右端三枚更高刻线），图注写「轴还在往右长——最近四行刚刻上去」。
- `README.md`（`00c92638`，15749 → 16468 bytes）：`🧭 这个账号的地图` 表后补图 `ghrePwfg8X`（俯视几条细支线汇向一个小节点，一条末端薄片内壁透薄荷绿），配一句「八行不是平铺的清单，是几条收拢的线」；`✍️ 写过的一些东西` 段后补图 `p1GUavUchL`（一叠极薄横向纸页层层压起，一列页缘透薄荷绿），配一句「六十六篇就是这摞纸」；Essay 段图库括注 74 → 80。

**为什么**

上轮生成的两张图各悬着一半：`HE2mJnK4k0` 挂在台账注记里没有落页，`9cqLWYAr0c` 只进了图库。README 这轮补的，是它正文里最后两个「只有字没有图」的地方——账号地图那节是一张八行表，写过的东西那节是一串链接，读完都还不知道它们长什么形状。图数括注 74 落后于 80，是同一类过期口径，顺手收掉。

**复核**

- 两份都按 commit sha 钉住 raw 拉回与本地副本 `diff`：README **零差异**（16468 bytes）；`map.html` 差在四行手打表格的缩进（服务器版与我本地版的行首空格数不同，渲染无差）与文件末尾换行，已把本地副本对齐成服务器版（16439）。
- `map.html` 推前 `HTMLParser`：`err=[]`、`unclosed=[]`；`<tr>` 44（4 表头 + 22 轮次 + 其余清单）、`<figure>` 5。
- README 关键串计数：`355 款` 5、`420 个 .ets` 2、`121 张` 1、`66 篇` 1、`84 项赛事报名` 1、`前 3.7%` 2、`第 7 / 190` 1、两张新图尾号各 1。

**踩到的坑**

整篇重推大表时，手打的行很容易丢掉行首缩进——这一轮 `map.html` 新增的两行就没有前导空格，和同表其它行不齐。这类差异不影响渲染，但源码里一眼能看出是手打的，下次改这张表时顺手对齐。

**本轮生图 2 张**

- `ghrePwfg8X` — 俯视细线舆图：几条电蓝细线从左下、中下、右下方汇向中上方一个小节点，一条支线末端立着薄片、内壁透薄荷绿（2048×1152）→ README「账号地图」
- `p1GUavUchL` — 一叠极薄横向纸页层层压起，中偏右一列页缘与接缝透薄荷绿柔光（2048×1152）→ README「写过的一些东西」

两张均已备份到本地 `covers/`（现共 83 张）

## 图片底库（短链尾号，共 83 张）

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb` `9HJOe734Z8` `ypcIrUoDYu` `ZlHqk2R0nA` `wDy05oN9De` `v0HWjkDTVc` `G9RlvyIN62` `VqGllf98Cu` `95NNdAsUNQ` `OSimqCTQWe` `j3t1MtGkxM` `UqCacxRvqP` `DducTCU4Yb` `RBWs9omT8i` `9bxIvAkZsE` `wKkC2Ccyb1` `kYh1F22DZ4` `R7KprIbJxZ` `DDpi75bOYj` `BAWFhuzVU8` `ANxJAVwBLj` `5V6rHTroVS` `RDpEFLXbj7` `sPJG9b6oEH` `Eyt6UVKUTq` `xdPvhr3XUt` `pf3ho43IlH` `HFddI65lom` `ejjJHxwAHc` `YIMkGKcRXC` `zywN9L4vuR` `5uw3J5k2pd` `oECSlVU40W` `PyBTV3Z6yL` `gTLsNt8lYr` `R5t5Vx1xxW` `7ySqgfuT6S` `U8LH9powUe` `I90gdcvDjz` `I8tY2lCGrF` `MhuLvdzyXa` `TQUcrzVJt9` `OYdGLvwUi6` `VoqsTAGmyR` `KVwhtNDXdR` `1OZB8S6Oc0` `9cqLWYAr0c` `HE2mJnK4k0` `p1GUavUchL` `ghrePwfg8X`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。
> 同图不在两处重复使用（图库是存档页，收录已经用过的图，属于例外且只存在这一处）。

---

> 另：`HE2mJnK4k0` 已在 Round 35 落进 `map.html` §06，本轮起计入底库。

## 待办池（从高到低）

1. `gallery.html` 欠一个「Round 35」组：`p1GUavUchL` / `ghrePwfg8X` 已落在 README，但还没进存档（80 → 82）
2. 各仓 README 徽章风格不统一（统一成 shields.io flat-square 同一套色板：`2C5BFF` / `12D6C4`），连续多轮未动
3. `map.html` §05 页面清单 11 行里，四篇 Essay 只由 `essays.html` 一行代表；是否拆成逐页 15 行，待定
4. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**，已连续 31 轮 blocked）
5. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认，用户未表态）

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
- **台账拆分（2026-12-29 R31）**：Round 1–23 在 `docs/optimization-log-archive.md`，主台账只追加新轮次；两边都要能互相跳转
- **新入口要数清页面（2026-12-29 R32）**：把新页接进导航时，按「正文页清单」逐个 grep `repos.html` 计数，别靠印象；R31 就漏了四篇 essay 页
- **一组页面的导航要按组对表（2026-12-29 R33）**：四篇 Essay 是同一组，改 nav 时把四篇一起看，并把 001–004 之间的互链铺平；只改其中一篇，读的人在文章之间照样走不动
- **图数两套值要一起改（2026-12-29 R34）**：`gallery.html` 的计数是「脚本实时算 + 静态写死」两套，加图时静态值不同步，无脚本环境就停在旧数
- **整篇重推的大表要按同表缩进（2026-12-29 R35）**：手打新增行容易丢行首空格，渲染看不出、源码看得出来；下次动同一张表时顺手对齐

## Round 36 起改记法（2026-12-31 补记）

**发生了什么**

- Round 36 起，单轮记录改成一份一文件，落在 `docs/rounds/round-<N>.md`；主索引 `docs/rounds/README.md` 一行一轮，补记页 `docs/rounds/index-tail.md` 另存 153 起的一行。主台账此后只留底库、待办池与约束，不再逐轮追加。
- 到 Round 267 收尾时，逐轮文件已有 232 份（R36–R267）；主索引表体止于第 266 行、九万零一百二十四字节；补记页一百一十七行、五万四千八百七十八字节。
- 这一页停在 Round 35 的 41,119 字节，往后三百多行档案都不在这里，在 `docs/rounds/`。

**为什么拆**

- 这一页在 Round 35 已到 41KB，每轮整篇重推要吃掉单轮预算的大半；拆成一份一文件后，单轮只改一行，回拉核对也只核那一行。
- 主台账留下的是「怎么改」的规矩，逐轮的「改了什么」在档案页；两边各读各的，不互相重述。

**怎么找**

- 想知道某轮改了什么：先看主索引那一行，再进 `round-<N>.md`，正文里带 commit 短号与前后字节。
- 想知道某页被谁改过：`git log -- <path>` 最快；`docs/reading-map.md` 另有一张页与文件的对照表，连着十六页的一句话分工。
- 想核对数字：`docs/shortlink-inventory.md` 记短链与字节，`docs/site-nav-audit.md` 记 nav 与十六页合计，`docs/publish-checks.md` 记落稿前后的判据。

**这一页往下怎么走**

- 规矩继续追加在末尾这一段，逐轮记录不再回到这里。
- 若哪天要把 Round 36 起的逐轮话搬回来，按 R36–R60 一段拆推，一段一 commit，不整篇重写；搬之前先核主索引与补记页是否已经并到同一截面。
