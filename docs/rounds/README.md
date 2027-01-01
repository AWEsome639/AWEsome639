# 分轮记录 · docs/rounds

<p align="center"><img src="https://aka.doubaocdn.com/s/cBAghSiQ9f" alt="A row of thin glass plates standing on a thin blue line, the last few glowing mint" width="880"></p>

主台账 `docs/optimization-log.md` 从 Round 1 记到 Round 35，已经 41KB。整篇重推一次的成本不只是编辑器里的字数——服务端要再将它 base64 一遍，任何一处手误都会让线上文件变形（Round 36 就真发生过一次：第一次推 `gallery.html` 时 `content` 写成占位串，仓库里一度躺着一份 11 字节的文件）。

所以从 Round 36 起，每轮额外留一份单轮文件：**一个轮次一个文件，只增不改**。主台账继续留着，等它拆分之后再合并。

## 三个地方各管什么

| 在哪 | 管什么 | 覆盖范围 |
|---|---|---|
| [optimization-log.md](../optimization-log.md) | 主台账：每轮的改动、待办池、约束清单、图片底库 | Round 1 – 35 |
| [optimization-log-archive.md](../optimization-log-archive.md) | 更早的归档 | Round 1 – 23 |
| 本目录 `round-NN.md` | 单轮记录：这一轮到底写了什么、怎么验的 | Round 36 起 |

## 已存在的分轮文件

Round 36 到 Round 308，共二百七十三份，其中 153 起这九十八行在 Round 251 按顺序并入，251 至 258 八行在 Round 259 也按顺序并入。表内第 279 至 281 行的落库号也各引了上一笔，真值链写在 `docs/rounds/index-tail.md` 表后的订正条里，读表以那条为准，原字不改。补记页在 Round 291 又添了两节：「四列怎么读」讲四列各自怎么读，「号与字节的取法」讲那些数与号现从哪来、怎么核；Round 292 之后又添了第五条，记的是 CI 落库那四句尾段。Round 293 起载荷换成纯 `.py` 脚本，runner 只留取文件与 `exec` 两行，剥缩进那一步不再有。Round 296 另开一页 `how-a-round-works.md`，讲一刻钟里只做哪四件事、四份台账为何分两支、三个判落地的信号是什么。Round 297 一轮六笔数据提交，四次运行里三次红跑，三条教训写进了核对单：字节不当预测、尾行先量、历史段里的旧数不算脏。 Round 298 把「干跑只验逻辑」拆成两种情形：一字不改地搬运已有行文，干跑量与落地量完等；改过句子才只作逻辑校验。另记一个抄锚的坑：从 `repr()` 读会多带一个引号，照抄必不中。 Round 299 用五笔数据把第 298 行接上、四份台账收口到 371,627，一条没红；Round 300 另开一页 `three-hundred.md`，将三百轮的份数、页面与判据收在一处。 Round 301 用五笔数据将第 300 行接上、四份台账收口到 374,162，一条红跑都没有，两条经验都落在核对单里：runner 的 `run` 段若写成单行，命令里的冒号加空格会把 YAML 断在那里、Actions 连运行都不登记；重推一份内容没改过的 yml 不会变好，得先改内容再推。 Round 302 用五笔数据将第 301 行接上、四份台账收口到 375,633，一条没红；三页里 map 长 928 字节、index 长 501、now 只长 42（新卡比挤掉的那张略长）。两条错都落在核对单里：`<ul class="now">` 那行前头还有四个空格，按行首对齐去断言会零命中，得先 `strip`；干跑里打印的 `len` 若在改写之后取，左数其实是改后长度，会看着像回退。 Round 303 用五笔数据将第 302 行接上、四份台账收口到 377,053，一条没红；三页里 map 长 891 字节、index 长 484、now 只长 45。这一轮的改法换了地方：插行前不只断言锚那一行，将它的下一行也一并断言——`</table>`、空行、下一张卡的行首；同页三处同名的 `<ul class="now">` 就此分清，判据在下一行，不在这一行本身。 Round 304 用五笔数据将第 303 行接上、四份台账收口到 378,577，一条没红；三页里 map 长 907 字节、index 长 566、now 只长 51。两处错都在载荷上：站点载荷回执比本地少三字节，差的是一枚全角空格，键入通道把它留成了半角，后来改写成 `\u3000` 转义；表后句里先按上一轮长短写了估数「45 字节」，真数 51，另推一支四百零一字节的补丁只换那一短句，与主载荷同一支 runner 连跑。 Round 305 用六笔数据将第 304 行接上、四份台账收口到 380,072，一条没红；三页里 map 长 994 字节、index 长 534、now 反而短了 33（新卡比挤掉的那张短）。三处错都落在核对单里：补记页表行按「行号减 149」自推错了一位，真值就在上一轮页面里写着；改法不是重推整支载荷，另写六百六十六字节的补丁只换那一处；一字之差时改前改后字节可能全等，`git ls-tree` 看不出，得 `git show` 读字；`now.html` 反向瘦身不是回归。 Round 306 用五笔数据将第 305 行接上、四份台账收口到 381,561，一条没红；三页里 map 长 936 字节、index 长 591、now 反而短了 38（新卡比挤掉的那张短，连着两轮变短，不是回归）。三处错都不在「数」上，而在断言的形状：插行前要断言锚的下一行是 `</table>`，切片只取了八字节、读回 `    </ta` 与整串比必不等，改成对够长切片取 `startswith`；`<b>Round N</b>` 与 `<li>` 同在一行，「判据在下一行」不是处处适用；`now.html` 的台账句与新卡片都写 `round-305.md`，页内本就是两处，断言的数要按页面里本来有几处来定。 Round 307 用五笔数据将第 306 行接上、四份台账收口到 383,184，一条没红；三页里 map 长 956 字节、index 长 676、now 反而短了 9（新卡比挤掉的那张短，连着三轮变短，不是回归）。这一轮没出新错，只把一条做法定下来：一页里同名文件出现两次时，改行、不数总数——删旧卡写成整行过滤、再断言恰少一行，比先换字再数全页稳。 Round 308 用五笔数据将第 307 行接上、四份台账收口到 384,656，一条没红；三页里 map 长 909 字节、index 长 554、now 只长 9。这一轮在干跑里逮住一处顺序错：`index.html` 末句同一行里两处都含同一个档案名，先换前一处、后一处的锚串就没了、计数归零，改法是将两段合成一整串一次换；另将「切片要够长」落成了实数，锚串十个字节就写十三。

| 轮次 | 日期 | 文件 | 一句话 |
|---|---|---|---|
| 36 | 2026-12-29 | [round-36.md](round-36.md) | 图库一次补齐 34、35、36 三轮到 85 张；essays 的待写队列与 repos 的三条只读约定各配一张图 |
| 37 | 2026-12-29 | [round-37.md](round-37.md) | 主页 Essay 段第一次配图；全站轮次表补到第 37 行；页面清单配图；分轮记录自己有了索引 |
| 38 | 2026-12-29 | [round-38.md](round-38.md) | 图库补 37、38 两组到 89 张；Projects 的 Research 与 Practice 两节第一次有图；短链手敲错一次已修回 |
| 39 | 2026-12-29 | [round-39.md](round-39.md) | README 的图库计数 85 → 89；Stack 的写作与竞赛两节第一次有图，五节全齐 |
| 40 | 2026-12-29 | [round-40.md](round-40.md) | 图库收进第 39 轮两张到 91；README 与首页图数一次对齐；Writing 的 04、06 两节第一次有图 |
| 41 | 2026-12-29 | [round-41.md](round-41.md) | 轮次表一次补到第 40 行；Map 的 §02、§04 各补一图；图库收第 40 轮两张到 93 |
| 42 | 2026-12-29 | [round-42.md](round-42.md) | Writing 的 01、03 两节第一次有图；图库收第 41 轮两张到 95；essays 首屏 banner 补上图注 |
| 43 | 2026-12-29 | [round-43.md](round-43.md) | Map 的 §01、§03 补上图，六节节节有图；图库收第 42 轮两张到 97；轮次表一次补到第 43 行 |
| 44 | 2026-12-29 | [round-44.md](round-44.md) | 图库收第 43 轮两张到 99；writing 的 §05、§08 各补一图，八节全部有图；轮次表补到第 44 行 |
| 45 | 2026-12-29 | [round-45.md](round-45.md) | 图库收第 44 轮两张到 101；writing 的 §02（最后一条裸节）补上图，八节全图稳定；引用位置改字一次，另发 commit 复原 |
| 46 | 2026-12-29 | [round-46.md](round-46.md) | map 的 §05 页面清单拆成逐页十五行（四篇长文各占一行），第 45 轮欠下的 `6s6YfCvNfn` 落地；轮次表补 45、46 两行 |
| 47 | 2026-12-29 | [round-47.md](round-47.md) | 首页 `.latest` 换到第 46 轮的实事（十五行表 + 图库一百零一），Map 卡片后补一张新图 `YG7y232Zt3`；13781 → 14193 |
| 48 | 2026-12-29 | [round-48.md](round-48.md) | 主页 README 的图库计数 97 → 104，页尾末行前补一张新图 `TltPIFTyxh`；17008 → 17248 |
| 49 | 2026-12-29 | [round-49.md](round-49.md) | 四个业务仓（shihai-harness / cad2bim-task002 / underwater-writeup / shihai-nfl-figs）的 README 顶部各补同一块三枚入口徽章；本轮 0 张新图 |
| 50 | 2026-12-29 | [round-50.md](round-50.md) | 再补三仓（nfl-bdb / onemore-privacy / cad2bim-work）的入口徽章；本轮 0 张新图 |
| 51 | 2026-12-29 | [round-51.md](round-51.md) | 再补两仓（oj-solutions / data-science-competitions）；十三篇里已有九篇带同一入口块；本轮 0 张新图 |
| 52 | 2026-12-29 | [round-52.md](round-52.md) | map 轮次表一次补到第 51 行（47–51 五行），轴图图注跟随改「最近十五行」；21920 → 22865 |
| 53 | 2026-12-29 | [round-53.md](round-53.md) | sitemap 补隐私页并给十三页每页挂一张代表图（2192 → 4915）；404 入口清单补到十三行（5419 → 5583） |
| 54 | 2026-12-29 | [round-54.md](round-54.md) | 站点仓 README 从三页扩到十三页（1976 → 3987）；天池仓页首补三枚入口徽章（8781 → 9278） |
| 55 | 2026-12-29 | [round-55.md](round-55.md) | 图库收第 45–48 轮四张到 105（31631 → 32852）；首页 Latest 换到实事（14193 → 14276） |
| 56 | 2026-12-29 | [round-56.md](round-56.md) | 主页 README 图库计数 104 → 105（17248 字字不变，只改一个数）；本索引一次补到 56 |
| 57 | 2026-12-29 | [round-57.md](round-57.md) | 地图轮次表一次补到第 57 行（22865 → 23975）；首页 `.latest` 换到 56、57 两轮的实事（14276 → 14307） |
| 58 | 2026-12-29 | [round-58.md](round-58.md) | one-more README 插入口徽章块（7455 → 7934），本索引补第 57 行；本轮 0 张新图 |
| 59 | 2026-12-29 | [round-59.md](round-59.md) | 站点仓 README 补三枚入口徽章（3987 → 4466）；主页 README 首排补一枚 `Repos` 徽章（17248 → 17400） |
| 60 | 2026-12-29 | [round-60.md](round-60.md) | essays 新建「How to read them」一节并给 JSON-LD 四篇补 description（8523 → 10458）；本索引一次补到 60 |
| 61 | 2026-12-29 | [round-61.md](round-61.md) | projects 补 `CollectionPage` JSON-LD（13 个 `SoftwareSourceCode` 节点）与 head 三项（12635 → 16649）；全站元信息普查表记入 round-61 |
| 62 | 2026-12-29 | [round-62.md](round-62.md) | gallery 补 `og:image:alt` 与 twitter 五项、页尾插 `@graph`（`ImageGallery` + `BreadcrumbList`）（32852 → 34822）；首页 `.latest` 换新（14307 → 14530） |
| 63 | 2026-12-29 | [round-63.md](round-63.md) | repos 与 stack 各补 twitter 三项（12009 → 12338、11987 → 12306）；repos 一处把→将已在台账记明 |
| 64 | 2026-12-29 | [round-64.md](round-64.md) | 新建 `colophon.html`（0 → 11374）：这一站怎么长出来的五节；本轮两张新图 |
| 65 | 2026-12-29 | [round-65.md](round-65.md) | sitemap 插 colophon 条目（4915 → 5286）；404 的入口与页面清单补到十四行（5583 → 5777） |
| 66 | 2026-12-29 | [round-66.md](round-66.md) | 首页四处接出 colophon，含新卡片与新图 `3sUAUFtF0v`（14530 → 15463）；站点仓 README 改十四页（4466 → 4685） |
| 67 | 2026-12-29 | [round-67.md](round-67.md) | 本索引补 62–66 五行、合并份数改三十一份（10514 → 11408）；404 的 head 补十二行元信息、清单改十四页（5777 → 6755） |
| 68 | 2026-12-29 | [round-68.md](round-68.md) | 首页五处收平十四页口径，Colophon 卡后新增 strip 落新图 `MfA2c9XMt7`（15463 → 15652）；一处 LinkedIn 百分号编码等长错字，另一 commit 改回 |
| 69 | 2026-12-29 | [round-69.md](round-69.md) | `map.html` 清单与轮次表收平到十四页、head 补 twitter 三项（23975 → 26624）；`colophon.html` §05 补节拍图 `FAfJeKwUyg`（11374 → 11749） |
| 70 | 2026-12-29 | [round-70.md](round-70.md) | 本索引补 67–69 三行、约定 18、19 入册，页首配 `cBAghSiQ9f`（11408 → 12811） |
| 71 | 2026-12-29 | [round-71.md](round-71.md) | `stack.html` 收尾落 `VFVfL8VSZv`、`repos.html` 补 Colophon 入口（12306 → 12732、12338 → 12448） |
| 72 | 2026-12-29 | [round-72.md](round-72.md) | `projects.html` 末节落 `cbu1TRv0qP`（16649 → 17080）；一次 31 字节占位稿事故，换来约定 20 |
| 73 | 2026-12-29 | [round-73.md](round-73.md) | `essays.html` 接出 Colophon、队列后落 `lbSit80svP`（10458 → 10918） |
| 74 | 2026-12-29 | [round-74.md](round-74.md) | `gallery.html` 接出 Colophon，含一次 2440 字节残页事故与复原；本索引补 70–73 四行、立约定 20（12811 → 14084） |
| 75 | 2026-12-30 | [round-75.md](round-75.md) | 四篇 essay 内页的 nav 接上 Colophon，payoff 与 harness-cost 各落一张新图；gates 因把原文「把」写成「将」连推三次才逐字节对齐 |
| 76 | 2026-12-30 | [round-76.md](round-76.md) | 最后一篇 `essay-harness.html` 接上 Colophon 并落 `9pDZfPz3AY`；`colophon.html` §04 计数收到三十九份、落 `kmMQTI0NF8`；本索引补第 75 行（14277 → 14488） |
| 77 | 2026-12-30 | [round-77.md](round-77.md) | 主页 README 收平「一刻钟」与十四页、落 `glnVDRwzkl`（17400 → 17571）；sitemap 补两张配图（5683 → 6111） |
| 78 | 2026-12-30 | [round-78.md](round-78.md) | `essays.html` 补 `twitter:image:alt`，读法四条后落「四杆共线」图（10918 → 11455）；一次 22 字节残页当场整页复原；本轮另补本文第 78 行 |
| 79 | 2026-12-30 | [round-79.md](round-79.md) | `essay-harness.html` 补 twitter 三项、加厚描述，第三节后落 `pWsZ4ZBFkb`（12989 → 13909）；一处「倉」等长漂字连发两个 commit 修回 |
| 80 | 2026-12-30 | [round-80.md](round-80.md) | `essay-gates.html` 补三项并落 `UIbVzW2ewj`（10290 → 11233）、`essay-harness-cost.html` 补三项并落 `VDkKAETLaS`（10963 → 11853） |
| 81 | 2026-12-30 | [round-81.md](round-81.md) | `essay-payoff.html` 收口（11193 → 12670），四篇 essay 的 head 至此全齐；sitemap 收进 R80/R81 四张新图（6563 → 7530）；首推九处漂字，四次推才逐字节对齐 |
| 82 | 2026-12-30 | [round-82.md](round-82.md) | 本索引补 79–82 四行、份数改四十六，表后落 `jjbeN5VBzH`；`round-81.md` 页首补 `6b2AaBsbkb`（15238 → 16448）；合并第三步推到 `round-81.md` |
| 83 | 2026-12-30 | [round-83.md](round-83.md) | 新建 `now.html`（0 → 7778）：四件在动的事、最近三轮、还欠着的三条；sitemap 插 now 条目并挂图（7530 → 7871）；页首落 `ivw1UqvP5Z` |
| 84 | 2026-12-30 | [round-84.md](round-84.md) | `index.html` 六处与 `404.html` 四处收平十五页（15652 → 15797、6755 → 6956），首页 Latest 换成 Now 主题；页首落 `uUrf5jzMAT` |
| 85 | 2026-12-30 | [round-85.md](round-85.md) | `map.html` 清单与轮次表收到十五页、footer 补 Now、轴图落 `I2r85hMoF2`（28266 → 30016）；首推一次 23 字节占位稿事故，当场整篇复原 |
| 86 | 2026-12-30 | [round-86.md](round-86.md) | 主页 README 徽章 14 → 15 并新插一枚 Now 徽章（17571 → 17907）、`now.html` 计数与最近三轮更新（7778 → 7807）；主页首推只发首屏 2397 字节，当场以该 blob 整篇重推复原 |
| 87 | 2026-12-30 | [round-87.md](round-87.md) | `projects.html` 补 Now 导航与十五页全量叙述、head 补 `twitter:image:alt`、Site 节末落 `b3qnCnjMlj`（17080 → 17662）；站点最后一处旧口径至此收平 |
| 88 | 2026-12-30 | [round-88.md](round-88.md) | 本索引补 83–88 六行、份数改五十三、合并第三步推到 `round-86.md`；sitemap 的 index 与 projects lastmod 收到 12-30 并补新图 |
| 89 | 2026-12-30 | [round-89.md](round-89.md) | `map.html` 轮次表补 85–88 四行、轴图图注改「最新四行」并落 `1fyLJBUyJO`（30016 → 31143）；首试一次锚点取自新句的空转，改整块替换后一次成 |
| 90 | 2026-12-30 | [round-90.md](round-90.md) | `now.html`「最近四轮」换 86–89、台账份数改五十四、两条 blocked 计数后推，落 `I7HFWZtTuZ`（7807 → 8451）；首推夹进两枚乱码字符，同篇重推收正 |
| 91 | 2026-12-30 | [round-91.md](round-91.md) | `sitemap.xml` 的 now 块补 `I7HFWZtTuZ`、map 块补 `1fyLJBUyJO`（8084 → 8548）；首推一处「右/石」等长漂字，整篇重推收正 |
| 92 | 2026-12-30 | [round-92.md](round-92.md) | 本索引一次性补 89–91 三行、份数改五十六、表后图注与合并第三步同步（17790 → 18467）；回拉 ROUND-IDENTICAL |
| 93 | 2026-12-30 | [round-93.md](round-93.md) | `now.html`「最近四轮」换 88–91、份数改五十六、两条 blocked 计数后推，落 `hQPuxQEmDB`（8451 → 8871） |
| 94 | 2026-12-30 | [round-94.md](round-94.md) | `sitemap.xml` 的 now 块补 `hQPuxQEmDB`、repos 块补 `nR5aBgcqsE` 并改 lastmod（8548 → 9049）；`repos.html` 补 Now 导航与新一节「这一页也在动」（12448 → 13240） |
| 95 | 2026-12-30 | [round-95.md](round-95.md) | `map.html` 轮次表一次补 89–94 六行、轴图后接 `1sjuSDD1bC`（31144 → 32563）；30KB 级整篇重推一次对齐，回拉 MAP-IDENTICAL |
| 96 | 2026-12-30 | [round-96.md](round-96.md) | `now.html` 换 92–95、两条 blocked 再后推、欠账段与新节各落一图（8871 → 9804）；`sitemap.xml` 补三图并清掉 map 块上一轮尾账（9049 → 9795） |
| 97 | 2026-12-30 | [round-97.md](round-97.md) | 这一页自己补自己：表体一次补 92–96 五行、份数写六十一、图注与合并计划同步（18467 → 19942），构造时踩到 `<p>` 嵌套，推送前重构；页首落一图 `jUAK2FN8zO` |
| 98 | 2026-12-30 | [round-98.md](round-98.md) | `now.html` 最近四轮换 94–97、份数六十一、两条 blocked 各后推一格、段后落一图（9804 → 10166）；`sitemap.xml` now 块补图（9795 → 10031），首推一处等长漂字同轮收正 |
| 99 | 2026-12-30 | [round-99.md](round-99.md) | 本索引一次补 97、98 两行、份数改六十三、表区末尾落 `AGPC2jS2sc`；主页 README 每一刻钟段换到 `NDQKEPbRLG`（17907 → 18224），首推三处旧行漂字同篇重推收正 |
| 100 | 2026-12-30 | [round-100.md](round-100.md) | `now.html` 最近四轮换 95–98、份数六十三、两条 blocked 各后推一格、段末落 `2ErcPU3v5X`（10166 → 10641）；`sitemap.xml` now 块补该图（10031 → 10289） |
| 101 | 2026-12-30 | [round-101.md](round-101.md) | 本索引一次补 99、100 两行、份数改六十五、图注改最右九根、表区末尾落 `RzTg2Ul9Wz`；主页 README 每一刻钟段改「一百轮」（18224 → 18222），两篇长文回拉 `cmp` 均 IDENTICAL |
| 102 | 2026-12-30 | [round-102.md](round-102.md) | `now.html` 最近四轮换 97–100、份数六十五、两条 blocked 各后推一格、段末连落两图（10166 → 11556）；`map.html` 已构造到 34308 但主动后推，理由写在本轮 |
| 103 | 2026-12-30 | [round-103.md](round-103.md) | `map.html` 轮次表补 95–101 七行、轴图图注改「最新七行」、第六节末接 `H7DxJKNnxM`（32563 → 34280），回拉 MAP-IDENTICAL；`sitemap.xml` 补三图（10289 → 11079） |
| 104 | 2026-12-30 | [round-104.md](round-104.md) | 本索引补 101–103 三行、份数改六十八、表区末尾落 `K7b5lZUC9i`；主页 README 每一刻钟段改「一百零三轮」（18222 → 18228），两篇长文回执 blob 与本地逐位相同 |
| 105 | 2026-12-30 | [round-105.md](round-105.md) | `now.html` 最近四轮换 101–104、份数六十八、两条 blocked 各后推三格、段末落 `EU7TgqzPN8`（11556 → 12015）；`map.html` 轮次表补 102–104 三行、第六节末接 `P3eUR6hPup`（34280 → 35336），两篇回拉均 IDENTICAL |
| 106 | 2026-12-30 | [round-106.md](round-106.md) | `sitemap.xml` 还清 104、105 两图（11079 → 11591），本索引补 104、105 两行、份数改七十、表区末尾落 `HihVoKmQ1J`；首推两处「把→将」等长漂字，同轮复原 |
| 107 | 2026-12-30 | [round-107.md](round-107.md) | 主页每一刻钟计数推到一百零六（18228），`now.html` 换 103–106 与份数七十（12015 → 12421），sitemap 收 `Ht54gY1biG`（11591 → 11835），三篇回拉均 IDENTICAL |
| 108 | 2026-12-30 | [round-108.md](round-108.md) | `map.html` 轮次表补 105–107 三行、第六节末接 `NLQldzKBMy`（35336 → 36549），本索引补 106、107 两行、份数改七十二、表区末落 `h8Jk9yVKnd`，sitemap 收 `NLQldzKBMy`（11835 → 12109），四篇回拉均 IDENTICAL |
| 109 | 2026-12-30 | [round-109.md](round-109.md) | 主页每一刻钟计数推到一百零八（18228 → 18405），`now.html` 换 105–108 与份数七十三（12421 → 12927），`round-109.md` 自己那行短 SHA 先写成误值、同轮订正为 `6e6c0f77` |
| 110 | 2026-12-30 | [round-110.md](round-110.md) | `sitemap.xml` 补 `UE6G2YKxoG`（12109 → 12344），本索引补 108、109 两行、份数改七十三、表区末尾落 `SAusKJ4hXm`，回拉 SITEMAP-IDENTICAL；`round-110.md` 里「趁」连错两次，三推才收正 |
| 111 | 2026-12-30 | [round-111.md](round-111.md) | 主页每一刻钟计数推到一百一十（18405 → 18628），`now.html` 换 107–110 与份数七十五（12927 → 13512），`sitemap.xml` 补 `Ug5jYFAb7j`（12344 → 12594），三篇回拉均 IDENTICAL |
| 112 | 2026-12-30 | [round-112.md](round-112.md) | 本索引补 110、111 两行、份数改七十五、表区末尾落 `MR1W2f3GEZ`（26255 → 27752）；`round-112.md` 首推多一「约」、删后收正 |
| 113 | 2026-12-30 | [round-113.md](round-113.md) | `map.html` 轮次表补 108–112 五行、轴图图注改「最新十八行」、第六节末接 `qnhBCnCA4f`（36549 → 38644），`sitemap.xml` 补 `KrDtSdnKls`（12594 → 13175），两篇回拉均 IDENTICAL |
| 114 | 2026-12-30 | [round-114.md](round-114.md) | `now.html` 换 109–112、份数七十七、两条 blocked 各后推一轮、段末落 `JPzDpfxPlc`（13512 → 13955）；主页 README 计数一百一十三并落 `J6Rlu3gFnJ`（18628 → 18888），两篇一逐位相同、一仅余末尾换行 |
| 115 | 2026-12-30 | [round-115.md](round-115.md) | 本索引表体一次补 112–114 三行、份数改七十八、合并第三步推到 `round-114.md`、页尾落 `FdklENwNHg`（27752 → 29615）；回拉 ROUNDS-IDENTICAL |
| 116 | 2026-12-30 | [round-116.md](round-116.md) | `now.html` 换 112–115、台账份数七十八、两条 blocked 各后推一轮、段末连落两图（13955 → 15103），回执 blob 与本地逐位相同；`round-116.md` 一处用字差异属预期 |
| 117 | 2026-12-30 | [round-117.md](round-117.md) | `sitemap.xml` 的 now 块一次补三图（13175 → 13913），`<image:image>` 收至 49；`round-117.md` 页首落 `tEnVpyIRr8`、中段 `duMdnFUwUh` |
| 118 | 2026-12-30 | [round-118.md](round-118.md) | `map.html` 轮次表补 113–117 五行、轴图图注改「最新二十三行」、第六节末接 `Btek34HDPI`（38644 → 40192），回拉 MAP-IDENTICAL；`round-118.md` 页首落 `rRD8CU4UGL` |
| 119 | 2026-12-30 | [round-119.md](round-119.md) | 本索引表体一次补 115–117 三行、份数改八十一、合并第三步推到 `round-117.md`（29615 → 32848）；首推误填占位串只落 15 字节，立即以该 blob 作 `sha` 重推；`round-119.md` 页首落 `EhdxIkfnHs` |
| 120 | 2026-12-30 | [round-120.md](round-120.md) | `sitemap.xml` 的 map 块补 `Btek34HDPI`、首页失效短链 `uWiolFZis6` 修为 `wUiolFZis6`（13913 → 14199），回拉 SITEMAP-IDENTICAL；首推退化成骨架版 13338，同轮按原文整篇重推 |
| 121 | 2026-12-30 | [round-121.md](round-121.md) | `now.html` 换 117–120、份数八十五、两条 blocked 各后推一轮、段末连落两图（15103 → 16145）；首推一处「挤梭去」错字与多一空行，同轮修字重推；`round-121.md` 页首落 `C63eX5RGAI` |
| 122 | 2026-12-30 | [round-122.md](round-122.md) | `sitemap.xml` 的 now 块补上在动页的两张新图，`<image:image>` 计数同步跟改 |
| 123 | 2026-12-30 | [round-123.md](round-123.md) | 本索引表体补 118–121 四行、份数改八十六，页尾再落一图 |
| 124 | 2026-12-30 | [round-124.md](round-124.md) | 主页 `README.md` 轮次计数改到一百二十三，并在「每一刻钟」段里落一张新图 |
| 125 | 2026-12-30 | [round-125.md](round-125.md) | `now.html`「最近四轮」换 121–124，两条 blocked 计数后推，段末落两张新图 |
| 126 | 2026-12-30 | [round-126.md](round-126.md) | 新建 `onemore.html` 案页，首屏和 §02 各落一图 |
| 127 | 2026-12-30 | [round-127.md](round-127.md) | `sitemap.xml` 收进 `onemore.html` 及它的两张配图 |
| 128 | 2026-12-30 | [round-128.md](round-128.md) | `index.html` 的导航和卡片接上新案页，首屏落一张新图 |
| 129 | 2026-12-30 | [round-129.md](round-129.md) | `repos.html` 接上专页入口，§02 和 §04 各落一图 |
| 130 | 2026-12-30 | [round-130.md](round-130.md) | `now.html`「最近四轮」换 126–129，两节段末各落一图 |
| 131 | 2026-12-30 | [round-131.md](round-131.md) | `onemore.html` 的 §03 和 §05 各补一节，各落一图 |
| 132 | 2026-12-30 | [round-132.md](round-132.md) | `sitemap.xml` 一次补进八张图，`<image:image>` 计数同步跟改 |
| 133 | 2026-12-30 | [round-133.md](round-133.md) | `one-more` 和 `underwater-writeup` 的 README 各加一节，各落一图 |
| 134 | 2026-12-30 | [round-134.md](round-134.md) | `oj-solutions` 和 `cad2bim-work` 的 README 各加一节，各落一图 |
| 135 | 2026-12-30 | [round-135.md](round-135.md) | `onemore-privacy` 和 `shihai-harness` 的 README 各加一节，各落一图 |
| 136 | 2026-12-30 | [round-136.md](round-136.md) | 主页 `README.md` 轮次计数改到一百三十六，落 `ICgVOUOP4j` |
| 137 | 2026-12-30 | [round-137.md](round-137.md) | `cad2bim-task002`、`shihai-nfl-figs`、`data-science-competitions` 三仓 README 各加一节 |
| 138 | 2026-12-30 | [round-138.md](round-138.md) | `tianchi-sql-camp-notes` 的 README 加一节，`now.html` 换 133–138 并落一图 |
| 139 | 2026-12-30 | [round-139.md](round-139.md) | 站点仓 `README.md` 4685 → 5461，Fourteen pages 改 Sixteen pages，清单补上两条 |
| 140 | 2026-12-30 | [round-140.md](round-140.md) | `sitemap.xml` 17674 → 17942 收进在动页新图；站点仓 README 5461 → 5460 只换一个数 |
| 141 | 2026-12-30 | [round-141.md](round-141.md) | `projects.html` 17662 → 18692 接上 One More 案页卡和一幅 band，JSON-LD、页脚同改 |
| 142 | 2026-12-30 | [round-142.md](round-142.md) | `sitemap.xml` 17942 → 18219 收进 projects 页新图；站点仓 README 5460 → 5696 追平这个数 |
| 143 | 2026-12-30 | [round-143.md](round-143.md) | `now.html` 追到 142 轮，两条 blocked 计数后推，段末落两张新图 |
| 144 | 2026-12-30 | [round-144.md](round-144.md) | `underwater-writeup` 3390 → 4645、`nfl-bdb-2027-university-track` 3020 → 4017，`essays.html` 11455 → 12873 加一节 |
| 145 | 2026-12-30 | [round-145.md](round-145.md) | `sitemap.xml` 18737 → 18959 补一图；`data-science-competitions` 4655 → 5755 加「三道闸」一节 |
| 146 | 2026-12-30 | [round-146.md](round-146.md) | 站点仓 `README.md` 5697 → 6749 新增 Where a change lands 一节 |
| 147 | 2026-12-30 | [round-147.md](round-147.md) | `map.html` 40192 → 41149，全页口径改十六页，nav、JSON-LD 补 One More |
| 148 | 2026-12-30 | [round-148.md](round-148.md) | `sitemap.xml` 18959 → 19257；站点仓 README 6749 → 7054 改 sixty-nine；`404.html` 7151 → 7805 |
| 149 | 2026-12-30 | [round-149.md](round-149.md) | `map.html` 41149 → 43311 轮次表补 118–133 十六行，页里旧口径全改 |
| 150 | 2026-12-30 | [round-150.md](round-150.md) | `map.html` 43311 → 45807 轮次表补 134–147 十四行，表接到最后一行 |
| 151 | 2026-12-30 | [round-151.md](round-151.md) | `sitemap.xml` 19257 → 19531 图数到七十；站点仓 README 7054 → 7373 改 seventy |
| 152 | 2026-12-30 | [round-152.md](round-152.md) | `now.html` 19627 → 19700，「最近四轮」换 148–151，台账行和两条 blocked 计数跟改 |
| 153 | 2026-12-30 | [round-153.md](round-153.md) | 主页 `README.md` 徽章与五入口表改十六页，底库轮次计数跟到 251 / 152 20,204 → 20,194 · `fa4d20fa` |
| 154 | 2026-12-30 | [round-154.md](round-154.md) | `docs/rounds/README.md` 表体一次接 122–152 三十一行，份数改一百一十七 33,812 → 38,128 · `a13f1efd` |
| 155 | 2026-12-30 | [round-155.md](round-155.md) | `gallery.html` 在 Round 45–48 那一节之后新增一段，说明这页停在 Round 48 34,862 → 35,337 · `dfdbf87f` |
| 156 | 2026-12-30 | [round-156.md](round-156.md) | 四个已有 issue 写 54 条技术评论，全部围着该仓已发布的真实数字 本轮 0 张图 |
| 157 | 2026-12-30 | [round-157.md](round-157.md) | `data-science-competitions` 十四枚 issue 写 51 条技术评论，逐条独立成题，另建 `COMMENT-INDEX.md` 本轮 0 张图 |
| 158 | 2026-12-30 | [round-158.md](round-158.md) | `now.html`、`COMMENT-INDEX.md` now 最近四轮换到 154–157；索引加一张「按事情查」十二行反查表 now 19,700 → 19,554；COMMENT-INDEX 4,881 → 6,901 · `a533f3d`、`7b8dfea` |
| 159 | 2026-12-30 | [round-159.md](round-159.md) | `404.html` Now 口径「最近三轮」→「最近四轮」，十六页清单前补一句台账出口 7,805 → 8,078 · `c445c503` |
| 160 | 2026-12-30 | [round-160.md](round-160.md) | `stack.html` §04 记下配图口径收口；新开 §06 附记，将台账四层结构画成表；JSON-LD 加「附记」 12,732 → 14,611 · `0a5bfacf`（含订正 `8fc70196`） |
| 161 | 2026-12-30 | [round-161.md](round-161.md) | `now.html` 最近四轮换 157–160，台账句改 `round-160.md`，两条 blocked 各推三轮 19,554 → 19,608 · `f1a44f38`（含订正 `2c292f6e`） |
| 162 | 2026-12-30 | [round-162.md](round-162.md) | `404.html`、新建 `index-tail.md` 主索引 39KB 整篇重推连推三轮不成，改路：153 起先记在这页；404 台账出口指出补记页 404 8,078 → 8,273 · `146f6573`、`516eaff9` |
| 163 | 2026-12-30 | [round-163.md](round-163.md) | `colophon.html` 十六页口径收平（十四→十六），nav 补 One More 与 GitHub 两处，新增「配图收口」与「索引补记」两段 12,068 → 13,412 · `cfcb0257` |
| 164 | 2026-12-30 | [round-164.md](round-164.md) | 新建 `docs/reading-map.md` 十六页一页一文件对照表、台账四层、改一页的规矩与三步流程、两条读路 0 → 4,997 · `39dcef09` |
| 165 | 2026-12-30 | [round-165.md](round-165.md) | `now.html` 最近四轮换 161–164，台账句改指 `round-164.md` 并补 reading-map 指向，两条 blocked 推到 62 / 118 19,608 → 19,722 · `a83e901c` |
| 166 | 2026-12-30 | [round-166.md](round-166.md) | `docs/reading-map.md` 补上漏掉的一行 `now.html`（十六页表原只有十五行）、台账体量追到 130 份 / 3,089 字节，并记下 colophon 两处数字已核 4,997 → 6,201 · `b1b939de` |
| 167 | 2026-12-30 | [round-167.md](round-167.md) | `colophon.html` 台账表「现一百二十八份」改为「一轮一份」不再挂会漂的数；「38,895 字节」改为「三万八千字节左右」；配图段跟上 R157–166 十轮 0 图 13,412 → 13,429 · `88bdb882` |
| 168 | 2026-12-30 | [round-168.md](round-168.md) | `docs/reading-map.md` 十六页表加一列「上次改」（`git log -1 --format=%h` 现取），字节全部重量；colophon 追到 13,429、补记追到 3,552 字节十五行、逐轮一文追到 133 份 6,201 → 7,383 · `38e6b6c2` |
| 169 | 2026-12-30 | [round-169.md](round-169.md) | `now.html` 最近四轮换 165–168，台账句改指 `round-168.md`，「这个站」一句补上 reading-map 新列；两条 blocked 推到 66 / 122 19,722 → 19,851 · `36239693` |
| 170 | 2026-12-30 | [round-170.md](round-170.md) | `stack.html`、`404.html` stack §06 台账改五层、补上补记页、去掉会漂的「第 159 次」并写明并入次序；404 将补记页写成「一行一轮」，新开一段将 reading-map 当找页入口 stack 14,611 → 15,385 · `66eed929`；404 8,273 → 8,664 · `e7c73b91` |
| 171 | 2026-12-30 | [round-171.md](round-171.md) | `docs/reading-map.md` 整篇重核：十九位置字节与「上次改」全部现量，台账表补成五层（加落点顺序），订正 `projects.html` 一行的「十一个」为十三个；首版一处形近乱码已单开订正 7,383 → 8,255 · `d35cb641` + 订正 `5207d7c3` |
| 172 | 2026-12-31 | [round-172.md](round-172.md) | `colophon.html` §04 台账表由四行补到五层（主台账 / 逐轮一文 / 主索引 / 补记页 / 落点顺序），页首与三级标题改「分成五层」，另将「十轮里一张新图也没有」收成不挂数 13,429 → 13,990 · `c16fc17a` |
| 173 | 2026-12-31 | [round-173.md](round-173.md) | `now.html` 最近四轮换 169–172，两条 blocked 推到六十九轮与一百二十五轮，台账句改指 `round-172.md`，页脚与 `dateModified` 一并改到 2026-12-31；首推两处形近字与 OG 短链字母顺序各订正一次 19,851 → 19,941 · `0d1b9987`（首推 `2f07dd3d`、订正 `53528eed`） |
| 174 | 2026-12-31 | [round-174.md](round-174.md) | `repos.html` 补两节：一仓算不算「能点进去看」的三条判据（首屏说得清 / 能重跑 / 有可核的锚），以及 Repos、Map、Colophon 三页分工；JSON-LD 补 ItemList 十三项，页脚补 Now 14,883 → 18,351 · `ed60730` |
| 175 | 2026-12-31 | [round-175.md](round-175.md) | `now.html` 最近四轮 169–172 → 171–174，台账句改指 `round-174.md` 与「已排到第 174 行」，两条 blocked 推到七十轮与一百二十六轮 19,941 → 19,939 · `d9c63e9` |
| 176 | 2026-12-31 | [round-176.md](round-176.md) | `index.html` 补「三个入口怎么分」一节：首页、Map、Repos 各接什么人，末了写明剩下十三页都从这三扇门里进；Latest 那一块从 round-128 改指 round-176 16,815 → 17,813 · `f8a322f8` |
| 177 | 2026-12-31 | [round-177.md](round-177.md) | `projects.html` 新开「这张表怎么读」一节三张说明卡（分组次序 / 两张卡不是仓 / 表外还剩什么），Stack 的提示句改回英文，JSON-LD 补 dateModified 18,692 → 20,373 · `9407b9fb` |
| 178 | 2026-12-31 | [round-178.md](round-178.md) | `now.html` 最近四轮换 174–177，台账句改指 `round-177.md` 与「已排到第 177 行」，两条 blocked 推到七十三轮与一百二十九轮；首笔误将正文填成占位符，下一笔整页写回 19,939 → 19,913 · `4a76d4a4`（占位符，已废）+ `83f30342` |
| 179 | 2026-12-31 | [round-179.md](round-179.md) | `404.html` 新开「先自查三步」与「地址的排法」两节：扩展名、大小写、目录斜杠，以及根地址、四个 `essay-` 前缀、隐私目录三种地址形状 8,664 → 9,958 · `ffc6f01` |
| 180 | 2026-12-31 | [round-180.md](round-180.md) | `essays.html` 新开「一页速览」四行表（判据 / 落点 / 入口）与「三种误读」一节，JSON-LD 补 `numberOfItems` 与 `dateModified`；首笔内联多敲一个「将」，下一笔整页订正 12,873 → 15,522 · `78d21689` + 订正 `0d0991a5` |
| 181 | 2026-12-31 | [round-181.md](round-181.md) | `docs/reading-map.md`、`essay-gates.html` 前者追平 R180（essays 行 15,522 / `0d0991a5`、逐轮 145 份、补记 6,968 / 二十八行、时点句改 Round 180）；后者新开第六节「自己写页面时，闸门只有一个指标」，nav 补 One More 与 Now，JSON-LD 补 dateModified reading-map 13,306 → 14,198 · `bc92e193`；essay-gates 11,233 → 13,325 · `48951f09` |
| 182 | 2026-12-31 | [round-182.md](round-182.md) | `onemore.html`、`docs/reading-map.md` 前者第五节封口（Map 已成第五条进路）并新开「三个容易问错的问题」；后者同步 R182；首笔将那页整篇改写，下一笔逐字写回 onemore 12,154 → 13,616 · `ba294ae`；reading-map 14,198 → 16,253 · `853bc14c`（错件 `b9aacc46`） |
| 183 | 2026-12-31 | [round-183.md](round-183.md) | `essay-harness-cost.html`、`essay-payoff.html` 前者新开第六节「便宜一个数量级在什么情况下不成立」三种反向情形；后者新开第五节「这四个数怎么自己核一遍」（84=72+6+1+3+1+1、84−18=66、7÷190≈3.7%）；两页 nav 补 Now、JSON-LD 补 dateModified；首笔内容未送达成空提交，同参数重推落地 11,853 → 13,343 · `17bc374`；12,670 → 14,370 · `d4260d9`（空提交 `b4c12be`） |
| 184 | 2026-12-31 | [round-184.md](round-184.md) | `essay-harness.html`、`docs/reading-map.md` 前者 nav 补 Now 并新开「这个类比什么时候别用」（能用 / 别用 / 只用前半句三行表）；后者追平 R183 两页、同步本行、重写「只有一页不进 nav」那句；首笔三处形近字等长替换，下一笔订正 13,909 → 15,628 · `9afc90d`（错件 `5b843da`）；16,253 → 18,239 · `8a6ab247` |
| 185 | 2026-12-31 | [round-185.md](round-185.md) | `essay-harness.html`、`essay-harness-cost.html` 前者 nav 补 One More；后者 nav 补 One More 与 Essay 003/004、Colophon 与 Now 换到同序、页尾点名系列另两篇；两页内联时共 11 处「把」落成「将」（等长，逐页 diff 才见） 15,628 → 15,668 · `52ae49c`；13,343 → 13,723 · `8f2cf6f` |
| 186 | 2026-12-31 | [round-186.md](round-186.md) | `essay-gates.html`、`essay-payoff.html` 前者 nav 补 Essay 004、页尾点名另三篇、JSON-LD 挂 `isPartOf`；后者 nav 补 One More、Colophon/Now 换位、页尾点名另三篇、同挂 `isPartOf`；004 六处「把」落「将」，003 系列句初稿误带两个「把」改回 13,325 → 13,949 · `fbe1b39`；14,370 → 14,907 · `1dd456b` |
| 187 | 2026-12-31 | [round-187.md](round-187.md) | `essay-harness.html`、`essay-harness-cost.html`、`docs/reading-map.md` 前两页各在 JSON-LD 里补一句 `isPartOf`，四篇 Essay 的系列归属至此全齐、且都不含自指链接；reading-map 一次追平 R185 与 R186 的十六行表与五层台账，并改掉那句「十页带 Now」的旧统计——现十一页带、五页不带 15,668 → 15,801 · `7467bfa`；13,723 → 13,856 · `201f006`；18,239 → 20,329 · `6d2311b` |
| 188 | 2026-12-31 | [round-188.md](round-188.md) | `essay-harness.html`、`essays.html` 前者页尾补一句点名 002/003/004，四篇至此互相点名齐了；后者 hasPart 四条各补 `dateModified`，读法段补一条「每篇都留着另外三篇的出口」；001 顺手补上文件尾换行，十六页里只剩 index 与 002 两页无行尾 15,801 → 16,238 · `be2fd2a`；15,522 → 15,843 · `69c2254` |
| 189 | 2026-12-31 | [round-189.md](round-189.md) | `docs/reading-map.md` 追平 R188：时点句改 Round 188、十六行表两行换新（16,238 / `be2fd2a`、15,843 / `69c2254`）并在「回答什么」各补半句、台账表到 153 份（第 36–188 轮）、补记 10,114 字节三十六行、追加 R188 一段；20,749 字节一次内联成功，二万字节这一档首次推开 20,329 → 20,750 · `e2e6e62` |
| 190 | 2026-12-31 | [round-190.md](round-190.md) | `now.html`、`index-tail.md`、`docs/reading-map.md` 前者最近四轮换 186–189，将早先十三张 banner 收进 `<details>`、外留四张，两条欠账改成「八十余轮」「一百四十轮上下」；补记表体补到三十七行；后者一次追平 R189 并推到 21,837，二万字节这一档首次站稳 now 19,913 → 20,649 · `eec7205`；index-tail 10,114 → 10,497 · `3405404`；reading-map 20,750 → 21,837 · `3031e0b` |
| 191 | 2026-12-31 | [round-191.md](round-191.md) | `stack.html`、新建 `docs/site-nav-audit.md` 前者 nav 补 `onemore` 与 `now` 到十一条、新开 §07「走法」五行表；后者横看十六页导航谁缺谁不缺，首版报三页九颗（次日查出五页「缺 Home」是脚本的错） stack 15,385 → 17,035 · `900bad8`；audit 0 → 3,110 · `42cb406` |
| 192 | 2026-12-31 | [round-192.md](round-192.md) | `colophon.html`、`docs/site-nav-audit.md` 前者 nav 补 `now` 到十二条、新开 §06 将对照表的中文版写进页面；后者按 `.html` / `./` / `/` 三种写法重跑，销掉五页误报、缺口收到六颗、真缺口收到两页；writing 的 32,921 定稿勘明未推 colophon 13,990 → 15,702 · `4da573d`；audit 3,110 → 3,736 · `4919d1b` |
| 193 | 2026-12-31 | [round-193.md](round-193.md) | `now.html`、`index.html` 前者最近四轮换 189–192、台账句改指 `round-192.md`，「还欠着的」第二条按 R192 的审计重写为两页各缺三颗与两颗；后者 `Latest` 从 round-176 推到 round-192，并补上文件尾换行 20,649 → 20,877 · `566f4e6`；17,813 → 17,983 · `efad881` |
| 194 | 2026-12-31 | [round-194.md](round-194.md) | `docs/rounds/index-tail.md`、`now.html` 前者补 190、191、192 三行，表体三十七 → 四十行；后者最近四轮换 190–193、台账句改指 `round-193.md` 与「四十行，已排到第 192 行」，首推多写两个字，当笔另开订正 10,497 → 11,673 · `3c0d387`；20,877 → 20,875 · `351f07d` |
| 195 | 2026-12-31 | [round-195.md](round-195.md) | `docs/rounds/index-tail.md`、`now.html`、`essay-harness-cost.html` 前者一次补 193、194 两行（表体四十 → 四十二行）；中者最近四轮换 191–194、台账句改指 `round-194.md` 与「四十二行，已排到第 194 行」；后者只补文件尾换行，十六页正文至此全部带行尾 index-tail 11,673 → 12,340 · `25a2fdd`；now 20,875 → 20,827 · `0abec74`；002 13,856 → 13,857 · `e8b7630` |
| 196 | 2026-12-31 | [round-196.md](round-196.md) | `docs/rounds/index-tail.md`、`now.html`、`404.html` 前者补第 195 行（表体四十二 → 四十三行），第 193 行一处等长误字「两颗」被写成「两页」，当笔另开订正；中者最近四轮换 192–195、台账句改指 `round-195.md` 与「四十三行，已排到第 195 行」；后者新开「按意图查 · 先去哪一页」六条，`ul.pages` 复用既有样式、零 CSS 改动 index-tail 12,340 → 12,788 · `fb5bb6d`（订正 `e732374`）；now 20,827 → 20,773 · `b07903a`；404 9,958 → 11,398 · `451900f` |
| 197 | 2026-12-31 | [round-197.md](round-197.md) | `docs/rounds/index-tail.md`、`now.html`、`index.html` 前者补第 196 行（表体四十五 → 四十六行），首版锚串吞掉表后的空行、表格被空行截断，改锚后才落成纯增一行；中者最近四轮换 193–196、台账句改指 `round-196.md` 与「四十四行，已排到第 196 行」；后者 `Latest` 换成 404 的按意图查、轮次链接推到 196 index-tail 12,788 → 13,357 · `a630acc`；now 20,773 → 20,740 · `b53de61`；index 17,983 → 18,038 · `8aeb5ec` |
| 198 | 2026-12-31 | [round-198.md](round-198.md) | `now.html`、`docs/rounds/index-tail.md`、`index.html` 前者最近四轮换 194–197、台账句改指 `round-197.md` 与「四十五行，已排到第 197 行」；中者补第 197 行（表体四十六 → 四十七行），锚串沿用「197 行末换行 + 空行 + 标题」，一次成型；后者 `Latest` 从 404 的按意图查换成这一轮三笔，首稿反造出新的过期，改成「已到」并将次序调成 now → 补记 → 首页 now 20,740 → 20,781 · `62d223c`；index-tail 13,357 → 13,879 · `c97a14d`；index 18,038 → 17,953 · `4b57a7b` |
| 199 | 2026-12-31 | [round-199.md](round-199.md) | `now.html`、`docs/rounds/index-tail.md`、`index.html` 前者最近四轮换 195–198、台账句改指 `round-198.md` 与「四十六行，已排到第 198 行」；中者补第 198 行（表体四十七 → 四十八行），首推时多写了一行 ` 199 |
| 200 | 2026-12-31 | [round-200.md](round-200.md) | `docs/reading-map.md`、`now.html`、`docs/rounds/index-tail.md` 前一轮追死句子：reading-map 从二万一千八追到二万三千五，并订正 nav 段那句自相矛盾的话（`now.html` 不挂在公共 nav 上）；now 的最近四轮换 196–199、Round 195 整行挤出，台账句跟到 `round-199.md` 与「四十七行，已排到第 199 行」；补记补第 199 行。补记第 187 行「前两页」被写成「前三页」，等长、回执 size 相同而 blob 不同，回拉 diff 抓住后另开一笔写回 reading-map 21,837 → 23,506 · `ef5745c`；now 20,886 → 20,994 · `e1cd8c7`；index-tail 14,466 → 14,993 · `f4fd1fa`（订正 `705b055`） |
| 201 | 2026-12-31 | [round-201.md](round-201.md) | `index.html`、`docs/rounds/index-tail.md`、`docs/rounds/round-201.md` 首页 Latest 自 R199 起停了一轮，这一轮补上：Now 的最近四轮已到 196–199、台账句跟到 `round-199` 与四十七行、补记补第 199 行、reading-map 追到二万三千五并订正 nav 段那句；同页删掉「这一页的轮次链接推到 N」那句，因为它描述的是当轮正在做的动作，下一轮必成过期 index 18,048 → 18,203 · `51baeb2`；index-tail 14,993 → 15,685 · `12c79e3` |
| 202 | 2026-12-31 | [round-202.md](round-202.md) | `now.html`、`docs/rounds/index-tail.md`、`docs/rounds/round-202.md` Now 的最近四轮从 196–199 换到 197–200，一次将 Round 196 与 Round 197 两行清掉——R201 改过首页与补记却没进这一页，每轮只挤最旧一行会永远欠着；台账句跟到 `round-200` 与四十八行。补记补第 201 行，另新建 round-202 档 now 20,994 → 21,091 · `4bd2455`；index-tail 15,685 → 16,206 · `5f81a8f` |
| 203 | 2026-12-31 | [round-203.md](round-203.md) | `now.html`、`docs/rounds/index-tail.md`、`docs/rounds/round-203.md` 前者最近四轮从 197–200 换到 199–202、一次将 197 与 198 两行清掉，台账句跟到 `round-202.md` 与「四十九行，已排到第 201 行」；中者补第 202 行（表体五十一 → 五十二行）；后者建档，同笔内抹去两版草稿痕迹。补记页第 198 行「成型」被写成「成塑」，等长、回执 size 与本地同为 16,655 而 blob 不等，回拉 diff 抓住后另开一笔写回 now 20,994 → 21,043 · `23ce407`；index-tail 16,206 → 17,271 · `67f4374`（订正 `0c1223a`） |
| 204 | 2026-12-31 | [round-204.md](round-204.md) | `now.html`、`docs/rounds/round-204.md` 前者最近四轮从 199–202 换到 200–203、一次将 199 与 200 两行清掉，台账句跟到 `round-203.md` 与「五十一行，已排到第 203 行」；后者建档。本页当轮未补行，此行由 R207 一并追记 now 21043 → 21111 · `a888e5f`；round-204 新建 · `1edafc3` |
| 205 | 2026-12-31 | [round-205.md](round-205.md) | `docs/reading-map.md`、`docs/rounds/round-205.md` 前者一处共六行：十六页表首页行与 Now 行换新值、逐轮一文格改挂量级不挂份数、补记格换新值、时点句推到 Round 204，并在「这一页自己的账」末尾追加 R201–R204 一段，单次整篇内联 24,684 字节刷新已验证上限；后者建档，记下引用旧句最易被自己用字习惯改掉这条 reading-map 23,506 → 24,684 · `9cd7587`；round-205 新建 · `f81f4b7` |
| 206 | 2026-12-31 | [round-206.md](round-206.md) | `index.html`、`docs/rounds/round-206.md` 前者 `Latest` 整段换成 R201–R204 四轮实情、轮次链接从 `round-199` 推到 `round-205`，回拉零行差、短链 19 处未动；后者建档。本页 204–206 三行由 R207 一次补齐，表体五十三 → 五十六行 index 18,203 → 18,353 · `de69682`；round-206 新建 · `7708a47` |
| 207 | 2026-12-31 | [round-207.md](round-207.md) | `docs/rounds/index-tail.md`、`docs/rounds/round-207.md` 前者一次补第 204–206 三行（表体五十三 → 五十六行），将欠着的三轮一并清掉，行内只写可数的行数、不写本页自己的新字节；后者建档。锚串用「维护口径」标题前那一处，未吞掉表后空行 index-tail 17,271 → 18,483 · `d44806f`；round-207 新建 · `af8b377` |
| 208 | 2026-12-31 | [round-208.md](round-208.md) | `now.html`、`docs/rounds/round-208.md` 前者两处：台账句改指 `round-206.md` 与「五十六行，已排到第 206 行」；最近四轮从 200–203 换到 203–206，Round 200、201、202 三行挤出、203 上提一位、新补 204–206 三条。短链二十六处原样 now 21,111 → 21,148 · `5bba59d`；round-208 新建 · `0201218` |
| 209 | 2026-12-31 | [round-209.md](round-209.md) | `docs/rounds/index-tail.md`、`index.html`、`docs/rounds/round-209.md` 前者改第 203 行三处千位逗号（`now 20,994 → 21,043`、`index-tail 16,206 → 17,271`、`16,655`），纯数字格式、值不改，故改原行而不另开订正行；次者 `Latest` 换到 R205–R207 四轮实情、轮次链接从 `round-205` 推到 `round-207`；后者建档 index-tail 18,483 → 18,488 · `dad1eac`；index 18,353 → 18,495 · `dca6550`；round-209 新建 · `30de5da` |
| 210 | 2026-12-31 | [round-210.md](round-210.md) | `docs/rounds/index-tail.md`、`now.html`、`docs/rounds/round-210.md` 前者补第 207、208 两行（表体五十六 → 五十八行），新行各带前置换行、未吞掉上一行的行尾；次者台账句推到 `round-209.md` 与「五十八行，已排到第 208 行」，最近四轮从 203–206 换到 206–209、将 203 至 205 三条挤出；后者建档，记下第 207 行写窄十七字节（20,941 → 20,924）那处，并将本地稿同步成线上版 index-tail 18,488 → 19,256 · `5a6bdf2`；now 21,148 → 20,924 · `2a78e11`；round-210 新建 · `77e58b9` |
| 211 | 2026-12-31 | [round-211.md](round-211.md) | `docs/rounds/index-tail.md`、`index.html`、`docs/rounds/round-211.md` 前者一次补第 209、210 两行（表体五十八 → 六十行），纯增两行、回拉零行差；次者 `Latest` 换到 R208–R210、轮次链接从 `round-207` 推到 `round-210`，短链 19 处未动；后者建档，并记下拿占位 `path` 去试工具、真在仓根建出一个 1 字节文件后随即删掉那件事 index-tail 19,256 → 20,345 · `a7ddc74`；index 18,495 → 18,498 · `0b45212`；round-211 新建 · `e76dcf8` |
| 212 | 2026-12-31 | [round-212.md](round-212.md) | `docs/reading-map.md`、`docs/rounds/index-tail.md`、`now.html`、`docs/rounds/round-212.md` 前者一次追七轮，四处换值（时点句改 Round 211、十六页表首页行改 18,498 / `0b45212`、Now 行改 20,924 / `2a78e11`、补记格改 20,345 与六十条），末尾追加 R205–R211 一段，整篇内联 25,707 字节一次成，将已验证上限从 24,684 抬到这一档；次者补上自己那一行（表体六十 → 六十一行），锚串沿用上一行末换行与空行，未将两行拼作一行；再次者两处：台账句改指 `round-210.md` 与「六十行，已排到第 210 行」，最近四轮从 206–209 换到 207–210；末者建档 reading-map 24,684 → 25,707 · `b9c1c19`；index-tail 20,345 → 20,878 · `3eced0e`；now 20,924 → 21,062 · `f94aa6d`；round-212 新建 · `11ac62b` |
| 213 | 2026-12-31 | [round-213.md](round-213.md) | `index.html`、`docs/reading-map.md`、`docs/rounds/round-213.md` 前者 `Latest` 换到 R209–R212 四件实情、轮次链接从 `round-210` 推到 `round-212`，开头一句改作「这一段每轮都会过时」，短链十九处与已发布数字一字未动；次者一次追平（时点句改 Round 212、Now 行改 21,062 / `f94aa6d`、补记格改 20,878 与六十一行）并在末尾追加一段，整篇内联 26,405 字节一次成，将已验证上限又从 25,707 抬了 698 字节；末者建档，并记下补记页第 212 行留到下一轮一齐补的取舍 index 18,498 → 18,641 · `63466fa`；reading-map 25,707 → 26,405 · `18887a0`；round-213 新建 · `831655d` |
| 214 | 2026-12-31 | [round-214.md](round-214.md) | `docs/rounds/index-tail.md`、`docs/rounds/round-214.md` 前者一次补第 212、213 两行（表体六十一 → 六十三行），锚串用「维护口径」标题前那一处、新行各带前置换行，`git diff --stat` 报 2 增 0 删、回拉零行差；后者建档，记下 Now 因行数与轮次两个数口径未定、故留到下一轮的那个取舍 index-tail 20,878 → 22,432 · `152afe4`；round-214 新建 · `dc285c8` |
| 215 | 2026-12-31 | [round-215.md](round-215.md) | `now.html`、`docs/rounds/round-215.md` 前者先将「N 行」的口径钉死（补记页表体行数含表头两行、「已排到第 M 行」是最新数据轮次），四轮从 207–210 换到 210–213、台账句推到 `round-214.md` 与「六十三行，已排到第 213 行」；首推两处等长错（「和鲸」落成「和鰶」、短链 `C63eX5RGAI` 落成 `C63e5XSGAI`），size 同为 21,161 而 blob 不等，单开一笔订正才写回；后者建档 now 21,062 → 21,161 · `fa969c1`（订正 `47b19ec`）；round-215 新建 · `711b76d` |
| 216 | 2026-12-31 | [round-216.md](round-216.md) | `docs/reading-map.md`、`docs/rounds/round-216.md` 前者一处共四行换值：时点句推到 Round 215、十六页表首页行换到 18,641 / `63466fa`、Now 行换到 21,161 / `47b19ec`、台账五层表的补记格换到 22,432 与六十三条；这一轮多抓到一处旧账——首页那一行早在 R213 就该跟着改，往后十六页表要逐行比、不能只盯当轮改的那一页。末尾续两段，记 R213–R215 三笔实情与短链那一课。整篇内联 28,012 字节一次成，将已验证上限从 26,405 抬到这一档；后者建档 reading-map 26,405 → 28,012 · `8f04b99`；round-216 新建 · `54d1f5f` |
| 217 | 2026-12-31 | [round-217.md](round-217.md) | `docs/rounds/index-tail.md`、`docs/rounds/round-217.md` 前者一次补第 214、215 两行（表行六十三 → 六十五），锚串沿用「维护口径」标题前那一处、新行各带前置换行，未吞掉表后空行。首推回执比本地少 1 字节：`cmp -l` 报的是第一字节，不是常见的末尾缺换行——这一页首行本就是空行，整篇内联时被当格式噪声吃掉；补回后 blob 与本地逐字相同。这条一并修正了旧判因表：少 1 字节有两种成因，只有 `cmp -l` 报的第一字节位置分得开。后者建档 index-tail 22,432 → 23,457 · `625fec7`（订正 `374353f`）；round-217 新建 · `b2c09e3` |
| 218 | 2026-12-31 | [round-218.md](round-218.md) | `docs/rounds/index-tail.md`、`docs/reading-map.md`、`docs/rounds/round-218.md` 前者一次补第 216、217 两行（表行六十五 → 六十七），一行记 R216 的四行换值与首页那处旧账、一行记 R217 的 1 字节与首字节判因，锚串沿用「维护口径」标题前那一处、新行各带前置换行；次者三处换值（时点句推到 Round 217、补记格换成 23,457 与六十五条）并在末尾续一段记 R216–R217，整篇内联 29,223 字节一次成，自 R189 起第六次刷新已验证上限（20,750 / 24,684 / 25,707 / 26,405 / 28,012 / 29,223）。同一轮还发出一笔空提交 `4d323d1`：首推回执与本地稿差 12 字节，实为本地那句多写 4 个汉字、线上首推本就写对，`content.sha` 与 `size` 原地不动即空提交，本地稿随即同步成线上版并照线上记账 index-tail 23,457 → 24,805 · `244cffe`；reading-map 28,012 → 29,223 · `a025605`；空提交 `4d323d1` 不抵；round-218 新建 · `3b0c080` |
| 219 | 2026-12-31 | [round-219.md](round-219.md) | `docs/rounds/index-tail.md`、`docs/glossary.md`、`docs/rounds/round-219.md` 前者补第 218 行（表行六十七 → 六十八），锚串沿用「维护口径」标题前那一处、新行自带前置换行；次者新建词条页，将十几个容易写歪的词钉死在一处（十四个词条 + 三层索引怎么分 + 读的顺序 + 写字的约定），此后指词不指页、指页不重写；末者建档 index-tail 24,805 → 25,826 · `0c7824`；glossary 新建 5,016 · `8ba3249`；round-219 新建 · `18779a8` |
| 220 | 2026-12-31 | [round-220.md](round-220.md) | `now.html`、`docs/rounds/round-220.md` 前者两处：台账句推到 `round-219.md` 与「六十八行，已排到第 218 行」，最近四轮从 210–213 一次换到 216–219（落后多轮就一次换底，不一轮一轮挤）；末者建档，首推正文末尾误带一行写稿时敲的占位文字，同轮重推删掉 now 21,161 → 21,213 · `19d9183`；round-220 新建 · `6ba0330`（订正 `08a92f9`） |
| 221 | 2026-12-31 | [round-221.md](round-221.md) | `docs/reading-map.md`、`stack.html`、`docs/rounds/round-221.md` 前者四处换值（时点句、首页行、Now 行、补记格）并将 `docs/glossary.md` 接进「台账分五层」那段，末尾续 R218–R220 三笔判因；整篇内联 31,242 字节一次成，第七次刷新已验证上限。次者只在 §06 末补一段词条页与对照表的分工，首推出三处等长错、订正时又出一处，三笔才收住；末者建档 reading-map 29,223 → 31,242 · `7182785`；stack 17,035 → 17,456 · `3cefaac`（订正 `9471f2f`、`19df7ca`）；round-221 新建 · `5786a2f` |
| 222 | 2026-12-31 | [round-222.md](round-222.md) | `docs/rounds/index-tail.md`、`colophon.html`、`docs/rounds/round-222.md` 前者一次补第 219、220、221 三行（表行六十八 → 七十一），另将页首那句「等主索引下一次整篇重推时按顺序并入」改成实情——到 Round 221 为止这一步还没发生，这页是 153 起的主读入口；次者 §04 台账表与那一段各改实情，首推混进一个占位字符，订正一笔删掉；末者建档 index-tail 25,826 → 27,646 · `caac4f2`；colophon 15,702 → 16,041 · `4c4b4dc`（订正 `66f245c`）；round-222 新建 · `f8289ef` |
| 223 | 2026-12-31 | [round-223.md](round-223.md) | `stack.html`、`docs/rounds/index-tail.md`、`docs/rounds/round-223.md` 前者 §06 表格「补记页」那行改成实情——已排到两百多行、并入这一步始终没有发生，这页就是主读入口，紧接那段又补一句：真到并入那天，次序不能反。次者补第 222 行（表行七十一 → 七十二）。末者建档。同一轮两笔事故都在当场修好：`content` 填成占位串令整页缩成 11 字节、补记只写到第 195 行就发出，判法一并写进正文 stack 17,456 → 17,733 · `a174101`（首推 `6b6f561` 废）；index-tail 27,646 → 28,239 · `dea2e88`（首推 `e1f3875` 废）；round-223 新建 · `87e9db2` |
| 224 | 2026-12-31 | [round-224.md](round-224.md) | `docs/reading-map.md`、`index.html`、`docs/rounds/round-224.md` 前者四处换值（时点句推到 Round 223、`stack.html` 行换到 17,733 / `a174101`、`colophon.html` 行换到 16,041 / `66f245c`、补记格换到 28,239 与七十二条），尾段新开一段记 R222–R223 与那两笔事故的判法；整篇内联 32,641 字节一次成，将已验证上限从 31,242 再抬一档，回拉只多一个首部空行、一字节，已记账而未重敲全文。次者只动两行：`Latest` 段落后十一轮一次追平（首页、Now、Stack、Colophon 四页实情，加补记页与对照表三档字节），轮次一行改指 `round-223`，回拉零行差。末者建档 reading-map 31,242 → 32,641 · `462aefe`；index 18,641 → 18,767 · `29ebef6`；round-224 新建 · `3863f65` |
| 225 | 2026-12-31 | [round-225.md](round-225.md) | `docs/rounds/index-tail.md`、`now.html`、`docs/rounds/round-225.md` 前者一次补第 223、224 两行（表行七十四 → 七十五），第 223 行记 stack 的实情句与同轮那两笔事故，第 224 行记阅读地图四处换值与首页追平及那一字节差；次者只改两处位置——台账句推到 `round-224.md` 与「七十四行，已排到第 224 行」，最近四轮从 216–219 一次换底到 221–224，四条只写已落地的动作与字节；末者建档。本轮两处自纠都在本地改住：首行空行的页 `content` 开头照留一个换行，回拉一字不差，反证上一轮那个多出的首部空行是自己多给；整行替换四行「最近四轮」时新行漏了行首六个空格缩进，`git diff` 一眼看出、补齐才内联 index-tail 28,239 → 30,663 · `49ea417`；now 21,213 → 21,170 · `fdef5ff`；round-225 新建 · `334419e` |
| 226 | 2026-12-31 | [round-226.md](round-226.md) | `docs/rounds/index-tail.md`、`now.html`、`docs/rounds/round-226.md` 前者补第 225 行（表行七十五 → 七十六），页首那句「到 Round 221 为止」一并推到 Round 225；中者两处：台账句推到 `round-225.md` 与「七十五行，已排到第 225 行」，最近四轮从 221–224 换到 222–225；后者建档，首推「自指字节」多写一个「字」，单开一笔订正 index-tail 29,746 → 30,663 · `3eab07a`；now 21,170 → 21,184 · `2354b10`；round-226 新建 · `d6c2532`（订正 `3ef76cf`） |
| 227 | 2026-12-31 | [round-227.md](round-227.md) | `docs/reading-map.md`、`docs/rounds/round-227.md` 前者只动一页：收掉 R224 多给的首部空行（首字节由 `0a` 变 `#`）、时点句推到 Round 226、首页行换到 18,767 / `29ebef6`、Now 行换到 21,184 / `2354b10`、补记格换到 30,663 与七十五条，账段接记 R224–R226 与三条新判法；整篇内联 34,097 字节一次成，将已验证上限从 32,641 再抬一档。后者建档，首推将「现」写成「世」（等长形近字、size 一字未差），回拉 `diff` 才抓住，单开一笔订正 reading-map 32,642 → 34,097 · `ddf1ca5`；round-227 新建 · `e8eb941`（订正 `ea38c75`） |
| 228 | 2026-12-31 | [round-228.md](round-228.md) | `docs/rounds/index-tail.md`、`docs/rounds/round-228.md` 前者只动一页：页首那句「到 Round 221 为止」推到 Round 227，表内一次插入三行（第 226、227 两行与一行第 225 订正，订正写明 29,746 → 30,663 实为 R226 的 `3eab07a`）；30,663 → 32,243，将已验证上限从 30,663 再抬一档。后者建档，三行自指字节先写 533／621／426、真值 558／656／366，等位数写错而 size 不变，单开一笔订正 index-tail 30,663 → 32,243 · `b848d60`；round-228 新建 · `e1df04f`（订正 `9ee53ee`） |
| 229 | 2026-12-31 | [round-229.md](round-229.md) | `now.html`、`docs/reading-map.md`、`docs/rounds/round-229.md` 前者两处：台账句推到 `round-228.md` 与「七十八行，已排到第 227 行」，最近四轮换到 225–228；21,184 → 21,092。中者四处换值：时点句推到 Round 228、Now 行换到 21,092 / `492e009`、补记格换到 32,243 与七十八条，尾段记 R228 与 R229 两处教训；34,097 → 34,967，将已验证上限再抬八百七十字节。后者建档，首推混进两个不可见方向符 U+202A／U+202C 且「跨仓」误成「跳仓」，单开一笔订正 now 21,184 → 21,092 · `492e009`；reading-map 34,097 → 34,967 · `7b85a14`；round-229 新建 · `b5e7da9`（订正 `c1324c2`） |
| 230 | 2026-12-31 | [round-230.md](round-230.md) | `index.html`、`docs/rounds/round-230.md` 前者只动两行：`Latest` 段从停在 R224 的旧口径整段换成 R225–R229 的实情（`now.html` 三笔、`stack.html` 与 `colophon.html` 无新笔、补记页两跳、reading-map 两跳），分轮链接 `round-223` → `round-229`；18,767 → 19,065，`diff --stat` 只报 2 增 2 删。后者建档，首推留两处「把」，同轮单开一笔改「将」，等长故 size 一字未差而 blob 变，靠回拉逐行计数才见 index 18,767 → 19,065 · `bc903abe`；round-230 新建 · `2cf1faf`（订正 `83be581`） |
| 231 | 2026-12-31 | [round-231.md](round-231.md) | `docs/rounds/index-tail.md`、`docs/rounds/round-231.md` 前者一次补第 228、229、230 三行，将欠着的三轮清掉，页首那句一并推到 Round 230；后者建档 index-tail 32,243 → 34,125 · `60b4560`；round-231 新建 · `5fa2ed8`（订正 `7904f28`） |
| 232 | 2026-12-31 | [round-232.md](round-232.md) | `now.html`、`docs/glossary.md`、`docs/rounds/round-232.md` 前者最近四轮一次换底、台账句推到 `round-231.md`；中者补三条词条，首推漏了文件尾换行、次笔补回；后者建档 now 21,092 → 21,210 · `72406f7`；glossary 5,016 → 5,872 · `6a94a91`，补回换行 5,873 · `a3fb5d2`；round-232 新建 · `11c3645`（订正 `a93a427`） |
| 233 | 2026-12-31 | [round-233.md](round-233.md) | `index.html`、`docs/glossary.md`、`docs/rounds/round-233.md` 前者 `Latest` 段整段重写，将三轮实情一次追平；中者补「回拉」与「自指数字」两条；后者建档，词条页首版两处「把」等长改「将」 index 19,065 → 19,397 · `0c723b6`；glossary 5,873 → 6,391 · `e7014b8`；round-233 新建 · `b06e963` |
| 234 | 2026-12-31 | [round-234.md](round-234.md) | `index.html`、`docs/publish-checks.md`、`docs/rounds/round-234.md` 前者 `Latest` 段再整段重写一次，篇幅短了二百多字节而事实更新到位；中者新建核对单，六段落成；后者建档，首版一处等长误写当轮订正 index 19,397 → 19,179 · `a965aff`；publish-checks 新建 3,500 · `e2945f7`（订正 `c575f72`）；round-234 新建 · `b39b984`（订正 `bfca99d`、`1b8e3a1`） |
| 235 | 2026-12-31 | [round-235.md](round-235.md) | `index.html`、`docs/publish-checks.md`、`docs/rounds/round-235.md` 前者首次整篇内联零偏差，反证偏差来自手上只有旧稿；中者追一条实证；后者建档并补号 index 19,179 → 19,213 · `75e76f8`；publish-checks → 3,922 · `80f90a8`；round-235 新建 · `4997196`（补号 `4c46efc`） |
| 236 | 2026-12-31 | [round-236.md](round-236.md) | `docs/reading-map.md`、`docs/glossary.md`、`index.html`、`docs/rounds/round-236.md` 前者对照表一次追平七轮；中者补「首行空行」「占位串」「短号 sha」三条；再次者 `Latest` 跟到当期；末者建档，扫出一个字面问号后改住 reading-map 34,967 → 37,085 · `a4c532b`；glossary 6,391 → 7,056 · `4804ae3`；index 19,213 → 19,250 · `7b97b31`；round-236 新建 · `28ead41` |
| 237 | 2026-12-31 | [round-237.md](round-237.md) | `now.html`、`index.html`、`docs/publish-checks.md`、`docs/rounds/round-237.md` 前者两处（最近四轮换底 232–235、台账句推到 `round-236.md` 与二百零一份）；次者 `Latest` 整段重写、短了 154 字节；再次者两条实证；末者建档，唯一偏差是推送前自查改住的六格缩进 now 21,210 → 21,242 · `b3a9885`；index 19,250 → 19,096 · `00afb30`；publish-checks 3,922 → 4,481 · `8713214`；round-237 新建 · `2d88d54` |
| 238 | 2026-12-31 | [round-238.md](round-238.md) | `docs/glossary.md`、`docs/publish-checks.md`、`docs/rounds/round-238.md` 前者补「块起点」「现版全文」「写短」三词，后两条正是 R237 六格缩进与「手上只有旧稿」两次偏差的总结；次者添两条实证（等长换字 `size` 看不出、本地稿要跟线上版对齐）；末者建档 glossary 7,056 → 7,981 · `0f5fe77`；publish-checks 4,481 → 5,227 · `e16a20f`；round-238 新建 · `870fbf8` |
| 239 | 2026-12-31 | [round-239.md](round-239.md) | `now.html`、`docs/rounds/round-239.md` 前者两处（最近四轮换底 235–238、台账句推到 `round-238.md` 与二百零三份，行数半句仍写补记页线上截面）；末者建档 now 21,242 → 21,103 · `ae24cff`；round-239 新建 · `ffa5c69` |
| 240 | 2026-12-31 | [round-240.md](round-240.md) | `docs/rounds/index-tail.md`、`docs/publish-checks.md`、`docs/rounds/round-240.md` 前者补第 231–237 七行、页首推到 Round 237，整篇独占一笔；次者添一条实证并立「大内联独占一轮」，首推「栽」落成形近字、另开订正；末者建档 index-tail 34,125 → 36,867 · `bf35993`；publish-checks 5,227 → 5,893 · `7a26d34`／`ad0eb7c`；round-240 新建 · `d810e1a` |
| 241 | 2026-12-31 | [round-241.md](round-241.md) | `docs/shortlink-inventory.md`、`docs/publish-checks.md`、`docs/rounds/round-241.md` 前者新建，将全站十六页短链处数与唯一值逐页数出一份底数，首推 `index.html` 那枚处数写成 3、另开订正；次者添一条实证，首推误落一处裸下划线、另开订正；末者建档 shortlink-inventory 新建 4,213 → 4,499 · `86c7ded`／`5402fc3`；publish-checks 5,893 → 6,600 · `c8a5836`／`1c443e9`；round-241 新建 · `76f31bb` |
| 242 | 2026-12-31 | [round-242.md](round-242.md) | `now.html`、`docs/publish-checks.md`、`docs/rounds/round-242.md` 前者三处（台账句推到 `round-241.md`、二百零六份与八十八行、四轮换底 238–241、正文补短链总账一句）；次者添一条实证（短链计数相等不证每串未错位）；末者建档 now 21,103 → 21,092 · `4b220c9`；publish-checks 6,600 → 7,334 · `38f58ef`；round-242 新建 · `f90ecea` |
| 243 | 2026-12-31 | [round-243.md](round-243.md) | `index.html`、`docs/publish-checks.md`、`docs/rounds/round-243.md` 前者只动两行、整篇重发，篇幅短了五百余字节而事实更新到位；次者添一条实证（只动两行的页面也要整篇重发）；末者建档 index 19,096 → 18,567 · `0de4ab3`；publish-checks 7,334 → 8,080 · `840cee0`；round-243 新建 3,786 · `467f6f4` |
| 244 | 2026-12-31 | [round-244.md](round-244.md) | `docs/shortlink-inventory.md`、`docs/publish-checks.md`、`docs/rounds/round-244.md` 前者全表回核，抓出两处实差（`now.html` 记 21,001 实为 21,092、`index.html` 记 19,096 实为 18,567），合计 322,984 → 322,546，三个计数各自标口径；次者添一条实证；末者建档 shortlink-inventory 4,499 → 5,416 · `d11f296`；publish-checks 8,080 → 9,185 · `6c1859d`；round-244 新建 4,183 · `651cc41` |
| 245 | 2026-12-31 | [round-245.md](round-245.md) | `docs/rounds/index-tail.md`、`docs/rounds/round-245.md` 前者补第 238–242 五行、页首推到 Round 242，仍独占一笔；末者建档，立「先按源文件重数现版行数再定新值」 index-tail 36,867 → 38,927 · `947daa7`；round-245 新建 3,328 · `6f20ca1` |
| 246 | 2026-12-31 | [round-246.md](round-246.md) | `now.html`、`docs/publish-checks.md`、`docs/rounds/round-246.md` 前者两处（台账句推到 `round-245.md` 与份数、四轮换底）；次者添一条实证并立「同一短句一页出现两次时锚串要加长」，本地多一个空行未落到线上；末者建档 now 21,092 → 21,196 · `f567249`；publish-checks 9,185 → 10,727 · `8f04ce2`；round-246 新建 3,940 · `cc340f8` |
| 247 | 2026-12-31 | [round-247.md](round-247.md) | `docs/reading-map.md`、`docs/rounds/round-247.md` 前者对照表一次追平七轮；次推订正仓名少一个大写 S，`size` 全等只差 blob，逐字节比出第 113 字节；末者建档 reading-map 37,085 → 39,221 · `831b52e`／`f32e89e`；round-247 新建 4,258 · `ec0e12b` |
| 248 | 2026-12-31 | [round-248.md](round-248.md) | `docs/rounds/index-tail.md`、`now.html`、`docs/shortlink-inventory.md`、`docs/rounds/round-248.md` 前者补第 243、244 两行、页首推到 Round 244；次者首推将 CSS 百分号落成两个、另开订正，回核短链处数未动；再次者跟改两格；末者建档，立「估算超三万九就主动缩行数」 index-tail 38,927 → 39,752 · `b9b17ae`；now 21,196 → 21,197 · `5b95e19`／`7d2c554`；shortlink-inventory 5,416 → 5,657 · `0c0e340`；round-248 新建 3,890 · `7491e2b` |
| 249 | 2026-12-31 | [round-249.md](round-249.md) | `docs/publish-checks.md`、`now.html`、`docs/shortlink-inventory.md`、`docs/rounds/round-249.md` 前者判因表添「差 0」一行，将 R247、R248 两段也记下去（10,727 → 12,250）；次者台账句推到 `round-248.md`、二百一十三份、「九十五行，已排到第 244 行」，四轮换底 244–247（21,197 → 21,166）；再次短链清单全表回核（5,657 → 5,883）；末者建档，专写「补记页为什么按住没推」一节 publish-checks 10,727 → 12,250 · `e50b85d`；now 21,197 → 21,166 · `7948498`；shortlink 5,657 → 5,883 · `18bceb5`；round-249 新建 · `2f8ed6b` |
| 250 | 2026-12-31 | [round-250.md](round-250.md) | `docs/rounds/index-tail.md`、`now.html`、`docs/shortlink-inventory.md`、`docs/publish-checks.md`、`docs/rounds/round-250.md` 前者改走一次性 workflow 由 CI 落库，补第 245–248 四行、页首推到 Round 248（39,752 → 41,289）；次者台账句推到 `round-249.md`、二百一十四份、「九十九行，已排到第 248 行」，四轮换底 245–248（21,166 → 21,160）；再次两份台账各改实情，核对单新开第七段将这条路写成四条规矩（5,883 → 6,141 与 12,250 → 13,475）；末者建档，首稿一处等长误字由 CI 订正 index-tail 39,752 → 41,289 · `2f3f1ab`；now 21,166 → 21,160 · `fc90ce3`；shortlink 6,141 与 publish-checks 13,475 · `3be1101`；round-250 新建 · `dbd537b`（订正 `e4f2e98`） |
| 251 | 2026-12-31 | [round-251.md](round-251.md) | 主索引表体一次从第 152 行接到第 250 行，页首份数句与四处实情同改；补记页补第 249、250 两行；核对单添一条实证；建档 README 38,128 → 83,028 · `d9feaf2`；index-tail 41,289 → 42,920 · 同上；publish-checks 13,475 → 13,862 · `6272181`；round-251 新建 3,828 · `5e7037d` |
| 252 | 2026-12-31 | [round-252.md](round-252.md) | 站点 `map.html` 轮次表从第 147 行一次接到第 252 行（补一百零五行），表后句改实情；短链清单三处换数；阅读地图五处换数并续一段；建档 map 45,807 → 62,903 · `2036339`；shortlink 6,141 → 6,416 · `7ce6a14`；reading-map 39,221 → 39,689 · 同上；round-252 新建 4,190 · `9819bab` |
| 253 | 2026-12-31 | [round-253.md](round-253.md) | Now 台账句推到 `round-252.md`、二百一十七份、一百零一行，四轮换底 249–252；首页 `Latest` 整段重写并指到 `round-252`；补记页补第 251、252 两行；份数句推到 Round 252、二百一十七份；建档 now 21,160 → 20,941 · `3af2dd8`；index 18,567 → 18,582 · 同上；index-tail 42,920 → 43,918 · `78a8fe9`；README 83,028 → 83,067 · 同上；round-253 新建 4,358 · `693cdb27` |
| 254 | 2026-12-31 | [round-254.md](round-254.md) | 写作页与图库页各补 nav 六颗（九条 → 十二条、九条 → 十一条），漏掉的六颗一次补齐；colophon §06 缺口表与两段说明改实情；审计单整表按实测重写，缺口一栏全为破折号；建档 writing 29,436 → 29,554 · `e0cb6d0`；gallery 35,338 → 35,409 · 同上；colophon 16,041 → 16,430 · 同上；site-nav-audit 3,736 → 4,899 · `2125b6e`；round-254 新建 4,188 · `198e301` |
| 255 | 2026-12-31 | [round-255.md](round-255.md) | 站点 `map.html` 轮次表补 253、254 两行；短链清单与阅读地图换数到 R255 截面；建档 map 62,903 → 63,413 · `407c7a5`；shortlink 6,755 → 6,964、reading-map 40,803 → 41,195 · `03839ed`；round-255 新建 5,557 · `31f1c91` |
| 256 | 2026-12-31 | [round-256.md](round-256.md) | 审计单收整到 5,263（§五 添 R255 一条、页首时点句与两行字节）；核对单开第七段讲大文件交 CI 落库；主索引份数句推到 Round 255、二百二十一；建档，首稿一处「把」由 CI 订正 site-nav-audit 4,899 → 5,263 · `35a87bf`（末行换行 `d3764c3`）；publish-checks 13,862 → 14,125 · `f4e6311`；README 83,067 → 83,064 · `1df5981`；round-256 新建 4,575 · `9dd4867` |
| 257 | 2026-12-31 | [round-257.md](round-257.md) | 短链清单与阅读地图换数到 R257 截面；补记页补第 255 行；主索引份数句推到 Round 257；建档，首版 workflow 锚串命中两行零提交，改带上下文后落库 shortlink 6,964 → 7,340 · `26e530d`；reading-map 41,195 → 41,905 · 同上；index-tail 45,045 → 45,508 · `5c530d8`；README 83,064 → 83,067 · `d886d37`；round-257 新建 3,842 · `1df1ee3` |
| 258 | 2026-12-31 | [round-258.md](round-258.md) | Now 台账句推到 `round-257.md`、二百二十二份、一百零六行，四轮换底 254–257；首页 `Latest` 整段重写并指到 `round-257`；三份台账同笔换数，全站合计收到 340,591；建档 now 20,941 → 21,001 · `68d0930`；index 18,582 → 18,519 · 同上；shortlink 7,730、reading-map 42,467、site-nav-audit 5,563 · `fefb6dd`；round-258 新建 3,914 · `3b438c6` |
| 259 | 2026-12-31 | [round-259.md](round-259.md) | 主索引表体一次接上 251 至 258 八行、页首份数句改实情；补记页补第 256–258 三行、页首记号推到第 258 行；Now 与首页同笔换数，全站合计 340,769；建档，一处等长形近字由 CI 订正 README 83,067 → 86,541 · `1c96229`；index-tail 45,508 → 47,259 · 同上；now 21,001 → 21,003 与 index 18,519 → 18,695 · `753b6f3`；reading-map 42,930、shortlink 8,058、site-nav-audit 5,845 · `061684b`；round-259 新建 4,986 · `0c0c8f0` |
| 260 | 2026-12-31 | [round-260.md](round-260.md) | 补记页补第 259 行、表行到一百一十条；Now 台账句推到 `round-259.md`、二百二十四份、一百一十行，四轮换底 256–259，首页 `Latest` 改「最近八轮」并指到 `round-259`；三份台账同笔换数，全站合计 340,885；建档 index-tail 47,259 → 48,199 · `adac45e`；now 21,003 → 21,057 与 index 18,695 → 18,757 · `c4e2232`；reading-map 43,174、shortlink 8,353、site-nav-audit 6,097 · `2e09876`；round-260 新建 4,747 · `4ce4f8f` |
| 261 | 2026-12-31 | [round-261.md](round-261.md) | 补记页补第 260 行、表行一百一十一；主索引表体接上 259 与 260 两行、份数句推到 Round 261 / 二百二十六份；Now 台账句推到 `round-260.md`、四轮换底 257–260，首页 `Latest` 改「最近九轮」、份数 225；三份台账同笔换数，全站合计 341,158；建档 |
| 262 | 2026-12-31 | [round-262.md](round-262.md) | 补记页补第 261 行、表行一百一十二；主索引表体接上第 261 行、份数句推到 Round 262 / 二百二十七份；Now 台账句推到 `round-261.md`，四轮换底 258–261，首页 `Latest` 改「最近十轮」、份数 226；三份台账同笔换数，全站合计 341,415，并将短链清单一处旧值补到 8,722；建档 |
| 263 | 2026-12-31 | [round-263.md](round-263.md) | 补记页补第 262 行、表行一百一十三；主索引表体接上第 262 行、份数句推到 Round 263 / 二百二十八份；Now 台账句推到 `round-262.md`，四轮换底 259–262，首页 `Latest` 改「最近十一轮」、份数 227；三份台账同笔换数，全站合计 341,639；建档 |
| 264 | 2026-12-31 | [round-264.md](round-264.md) | 补记页补第 263 行、表行一百一十四；主索引表体接上第 263 行、份数句推到 Round 264 / 二百二十九份；Now 台账句推到 `round-263.md`，四轮换底 260–263，首页 `Latest` 改「最近十二轮」、份数 228；三份台账同笔换数，全站合计 341,801，并将阅读地图一处旧值补到 9,468；建档，十一笔 |
| 265 | 2026-12-31 | [round-265.md](round-265.md) | 补记页补第 264 行、表行一百一十五；主索引表体接上第 264 行、份数句推到 Round 265 / 二百三十份；Now 台账句推到 `round-264.md`，四轮换底 261–264，首页 `Latest` 改「最近十三轮」、份数 229；三份台账同笔换数，全站合计 341,990，另将阅读地图两处「9841」补成「9,841」；核对单第七段添写法段、到 14,644；建档，十七笔 |
| 266 | 2026-12-31 | [round-266.md](round-266.md) | 补记页补第 265 行、表行一百一十六；主索引表体接上第 265 行、份数句推到 Round 266 / 二百三十一份；Now 台账句推到 `round-265.md`，四轮换底 262–265，首页 `Latest` 改「最近十四轮」、份数 230；三份台账同笔换数，全站合计 342,103，另将阅读地图表外那句短链清单补到 10,272；补列 R265 清单三笔；建档，十六笔 |
| 267 | 2027-01-01 | [round-267.md](round-267.md) | 补记页补第 266 行、表行一百一十七；主索引表体接上第 266 行、份数句推到 Round 267 / 二百三十二份；Now 台账句推到 `round-266.md`，四轮换底 263–266，首页 `Latest` 改「最近十五轮」、份数 231；三份台账同笔换数，全站合计 342,257，另将阅读地图表外那句短链清单补到 10,645、表内主索引格改记全量真数；主台账添「Round 36 起改记法」一节、到 42,883；建档，十三笔 |
| 268 | 2027-01-01 | [round-268.md](round-268.md) | 补记页补第 267 行、表行一百一十八；主索引表体接上第 267 行、份数句推到 Round 268 / 二百三十三份（等长）；Now 台账句推到 `round-267.md`，四轮换底 264–267，首页 `Latest` 改「最近十六轮」、份数 233；三份台账同笔换数，全站合计 342,550，两份时点句跨年改到 2027-01-01；建档，十一笔 |
| 269 | 2027-01-01 | [round-269.md](round-269.md) | 补记页补第 268 行、表行一百一十九；主索引表体接上第 268 行、份数句推到 Round 269 / 二百三十四份（等长）；站点 `map.html` 轮次表一次补 255–268 十四行；Now 台账句推到 `round-268.md`，四轮换底 265–268，首页 `Latest` 改「最近十七轮」 |
| 270 | 2027-01-01 | [round-270.md](round-270.md) | 三份描述型台账同笔换数到 R269 的截面，十六页合计 346,059（`c83d913`）；补记页添第 269 行 57,041 → 57,934、主索引表体接上第 269 行、份数句推到 Round 270 / 二百三十五份 91,085 → 91,447（同笔 `281d3ab`）；末者建档 |
| 271 | 2027-01-01 | [round-271.md](round-271.md) | 站点三页跟着 R270 走：map 补 269 与 270 两行、表后句改到第 270 行 66,573 → 67,179，Now 台账句到 `round-270.md`、四轮换底 267–270 21,609 → 21,647，首页 `Latest` 改「最近十八轮」、份数 235 20,219 → 20,363（三页同笔 `922c255`）；核对单第七段添纯文本载荷写法与三页实证 14,644 → 15,998；末者建档 3,199（`5468892`） |
| 272 | 2027-01-01 | [round-272.md](round-272.md) | 补记页与主索引接上第 270 与 271 两行、份数句推到 Round 271 / 二百三十六份 57,934 → 59,317、91,447 → 92,228（`83c2794`）；三份描述型台账同笔换数到 R271 截面，十六页合计 346,847（`aa29a60`）；末者建档 3,705（`3bce031`） |
| 273 | 2027-01-01 | [round-273.md](round-273.md) | 站点三页推前两轮：map 补 271 与 272 两行 67,179 → 67,732、Now 四卡换 269–272 21,647 → 21,375、首页 `Latest` 改「最近二十轮」20,363 → 20,708（三页同笔 `1343c00`）；三份描述型台账收口到十六页合计 347,473（`c31bcdd`）；末者建档 3,867（`b312951`） |
| 274 | 2027-01-01 | [round-274.md](round-274.md) | 索引两页接上 272 与 273 两行：补记页 59,317 → 60,895、主索引 92,228 → 92,927、份数句到二百三十八份（`5792379`）；站点三页推前，map 67,732 → 68,052、Now 21,375 → 21,299、首页 20,708 → 20,920（`01e51e0`）；三份台账收口到 347,929（`f84ca5b`）；建档后修一处手误（`53c8d62`） |
| 275 | 2027-01-01 | [round-275.md](round-275.md) | 索引两页接上第 274 行：补记页 60,895 → 61,682、主索引 92,927 → 93,327、份数句到二百四十份，并订正第 274 行文件列（`b45cfda`）；站点三页推前，map 68,052 → 68,487、Now 21,299 → 21,276、首页 20,920 → 21,121（`4e057c8`）；三份台账收口到 348,542（`b12d296`）；建档后另有小节号订正（`1aae279`） |
| 276 | 2027-01-01 | [round-276.md](round-276.md) | 索引两页接上第 275 行：补记页 61,682 → 62,574、主索引 93,327 → 93,751、份数句到二百四十一份，并订正第 274 行文件列（`415ee0e`）；站点三页推前，map 68,487 → 68,929、Now 21,276 → 21,243、首页 21,121 → 21,349（`9a818c9`）；三份台账收口到 349,179（`9145ab0`）；建档后另有份数读数订正（`277f30c`） |
| 277 | 2027-01-01 | [round-277.md](round-277.md) | 索引两页接上第 275 行：补记页 62,574 → 63,455、主索引 93,751 → 94,187、份数句到二百四十一份（`5f2a4c7`）；站点三页推前，map 68,929 → 69,365、Now 21,243 → 21,278、首页 21,349 → 21,601（`63d90b8`）；三份描述型台账收口到十六页合计 349,902（`d6e9bfc`）；建档 4,617，站点那支首推被字节闸拦在提交前，改好重推即过（`8371cf4`） |
| 278 | 2027-01-01 | [round-278.md](round-278.md) | 索引两页接上第 277 行：补记页 64,407 → 65,292、主索引 94,660 → 95,116、份数句到二百四十三份（`935a367`）；站点三页推前，map 69,365 → 69,792、Now 21,278 → 21,352、首页 21,601 → 21,849（`b949dff`）；三份描述型台账收口到十六页合计 350,651（`fe9cadb`）；核对单补两段实证到 17,007（`503afcc`）；建档 5,454（`f646721`） |
| 279 | 2027-01-01 | [round-279.md](round-279.md) | 索引两页接上第 278 行：补记页 65,292 → 66,326、主索引 95,116 → 95,572、份数句到二百四十四份（`11beae1`）；站点三页推前，map 69,792 → 70,223、Now 21,352 → 21,347、首页 21,849 → 22,149（`1146c34`）；三份描述型台账收口到十六页合计 351,377（`63c00d8`）；核对单补两段实证到 18,109（`2a2655e`）；建档 7,081（`cefd337`） |
| 280 | 2027-01-01 | [round-280.md](round-280.md) | 索引两页接上第 279 行：补记页 66,326 → 67,133、主索引 95,572 → 95,976、份数句到二百四十五份（`2c6a88b`）；站点三页推前，map 70,223 → 70,666、Now 21,347 → 21,458、首页 22,149 → 22,488（`9576275`）；三份描述型台账收口到十六页合计 352,270（`45ae917`）；建档 6,348（`b361d3a`） |
| 281 | 2027-01-01 | [round-281.md](round-281.md) | 索引两页接上第 280 行：补记页 67,133 → 67,924、主索引 95,976 → 96,380、份数句到二百四十六份（`a1f40b7`）；站点三页推前，map 70,666 → 71,063、Now 21,458 → 21,498、首页 22,488 → 22,736（`490cd50`）；三份描述型台账收口到十六页合计 352,955（`7f86465`）；建档 5,367（`b1df3d7`） |
| 282 | 2027-01-01 | [round-282.md](round-282.md) | 索引两页接上第 281 行：补记页 67,133 → 67,924、主索引 95,976 → 96,380、份数句到二百四十六份（`66f3dd3`）；站点三页推前，map 71,063 → 71,455、Now 21,498 → 21,498、首页 22,736 → 22,984（`50f8c6e`）；三份描述型台账收口到十六页合计 353,595（`f886551`）；建档 4,800（`b69370a`） |
| 283 | 2027-01-01 | [round-283.md](round-283.md) | 索引两页接上第 282 行：补记页 67,924 → 68,715、主索引 96,380 → 96,784、份数句到二百四十七份（`8be7c21`）；站点三页推前，map 71,455 → 71,847、Now 21,498 → 21,550、首页 22,984 → 23,229（`42d2a28`）；三份描述型台账收口到十六页合计 354,284（`80d6628`）；建档 5,040（`2ced433`，订正 `cfce1b6`） |
| 284 | 2027-01-01 | [round-284.md](round-284.md) | 索引两页接上第 283 行：补记页 68,715 → 70,109、主索引 96,380 → 97,375、份数句到二百四十八份（`943081a`）；站点三页推前，map 71,847 → 72,272、Now 21,550 → 21,538、首页 23,229 → 23,552（`c56c2ea`）；三份描述型台账收口到十六页合计 355,020（`515222d`）；建档 5,048（`404f0ff`） |
| 285 | 2027-01-01 | [round-285.md](round-285.md) | 索引两页接上第 284 行：补记页 71,215 → 72,317、主索引 97,779 → 98,192、份数句到二百四十九份（`c49d431`）；站点三页跟上，map 72,803 → 73,322、Now 21,613 → 21,651、首页 23,830 → 24,120（`38d9de1`）；三份描述型台账与核对单收口到十六页合计 355,904（`3ee4d6a`）；建档 5,279（`8499f2d`） |
| 286 | 2027-01-01 | [round-286.md](round-286.md) | 索引两页接上第 285 行：补记页 71,215 → 72,317、主索引 97,779 → 98,192、份数句到二百五十份（`1803679`）；站点三页跟上，map 72,803 → 73,322、Now 21,613 → 21,651、首页 23,830 → 24,120（`faf80a0`）；四份描述型台账与核对单收口到十六页合计 356,751（`334e13e`）；建档 5,328（`171b24d`） |
| 287 | 2027-01-01 | [round-287.md](round-287.md) | 索引两页接上第 286 行：补记页 72,317 → 73,335、主索引 98,192 → 98,608、份数句到二百五十一份（`b682c55`）；站点三页跟上，map 73,322 → 73,873、Now 21,651 → 21,692、首页 24,120 → 24,410（`7bc2d8b`）；四份描述型台账与核对单收口到十六页合计 357,633（`c060c93`）；建档 5,073（`e7cc9c6`） |
| 288 | 2027-01-01 | [round-288.md](round-288.md) | 索引两页接上第 287 行：补记页 73,335 → 74,381、主索引 98,608 → 99,024、份数句到二百五十二份（`9d46240`）；站点三页跟上，map 73,873 → 74,423、Now 21,692 → 21,680、首页 24,410 → 24,700（`45327ce`）；四份描述型台账与核对单收口到十六页合计 358,461（`c8d2ca9`）；建档 5,273（`49c7ce8`），另补一刀订正（`e85fe15`） |
| 289 | 2027-01-01 | [round-289.md](round-289.md) | 索引两页接上第 288 行：补记页 74,381 → 75,437、主索引 99,024 → 99,476、份数句到二百五十四份（`1d6743f`）；站点三页跟上，map 74,423 → 74,991、Now 21,680 → 21,674、首页 24,700 → 25,017（`cd8fe14`）；四份描述型台账与核对单收口到十六页合计 359,340（`2b52094`）；建档 5,082（`9222f3b`），另补一刀订正（`e4d34d5`） |
| 290 | 2027-01-01 | [round-290.md](round-290.md) | 索引两页接上第 289 行：补记页 75,437 → 76,577、主索引 99,476 → 99,928、份数句到二百五十四份（`863d52d`），订正条补记第 288 行落库号后停掉留位；站点三页跟上，map 74,991 → 75,583、Now 21,674 → 21,692、首页 25,017 → 25,334（`5eb2bd2`）；四份描述型台账与核对单收口到十六页合计 360,267（`37828c3`）；建档 5,120（`47f56bc`） |
| 291 | 2027-01-01 | [round-291.md](round-291.md) | 索引两页接上第 290 行：补记页 76,577 → 78,230、主索引 99,928 → 100,397、份数句到二百五十五份（`6388e1c`），表后新添一节「四列怎么读」、订正条就此收口；站点三页分三支各落一笔，map 75,583 → 76,166（`80cfc84`）、Now 21,692 → 21,694（`670f361`）、首页 25,334 → 25,668（`c20e38c`）；四份描述型台账与核对单收口到十六页合计 361,186（`019d5a6` / `fc12574`）；建档 4,535（`1614357`） |
| 292 | 2027-01-01 | [round-292.md](round-292.md) | 索引两页接上第 291 行：补记页 78,230 → 80,091、主索引 100,397 → 101,098、份数句到二百五十六份（`35e552b`），表后新添「号与字节的取法」一节；站点三页分两笔，map 76,166 → 76,659 与 Now 21,694 → 21,767（`e10077f`）、首页 25,668 → 26,084（`c9b113d`）；四份描述型台账与核对单收口到十六页合计 362,168（`5ddd38c` / `741a6a0`）；建档 4,741（`28b51c6`） |
| 293 | 2027-01-01 | [round-293.md](round-293.md) | 索引两页接上第 292 行：补记页 80,091 → 81,585、主索引 101,098 → 101,670、份数句到二百五十七份（`9670a21`）；载荷改纯 `.py`、runner 只剩取文件与 `exec` 两行，分层写进 `docs/ci/README.md`（`c49b57b`）；站点三页到 77,217 / 21,799 / 26,456（`65d81b5` / `a314f29`）；四份描述型台账收口到 363,130（`5c4db19` / `1d2f485`）；建档 4,575（`99d4f242`）、等宽替换订正（`6221d09`） |
| 294 | 2027-01-01 | [round-294.md](round-294.md) |
| 295 | 2027-01-01 | [round-295.md](round-295.md) | 索引两页接上第 294 行：补记页 82,707 → 83,859、主索引 102,298 → 102,863、份数句到二百五十九份（`8eb5520`）；站点三笔，map 77,908 → 78,992 与 Now 21,934 → 22,010（`81c99de`）、首页 26,973 → 27,371（`7109788`）、十三页的日期行一起收口成 `Last updated January 2027`（`e971383`）；四份描述型台账分两支收口到十六页合计 366,307（`e742e9d` / `e182555`）；建档 4,630（`2afabb9`） | 索引两页接上第 293 行：补记页 80,091 → 82,707、主索引 101,098 → 102,298、份数句到二百五十八份（`0b05b5f`）；站点五页，map 77,217 → 77,908 与 Now 21,799 → 21,934（`63c8cee`）、首页 26,456 → 26,973（`bcf4781`）、projects 与 writing 的页脚换词各短一字节（`7697eb5`）；四份描述型台账与核对单收口到十六页合计 364,471（`7923f5b` / `f109aa3`）；站点仓 `ci/README.md` 新建 2,869（`d4553d9`）；建档 4,663（`b33850b`） |
| 296 | 2027-01-01 | [round-296.md](round-296.md) | 索引两页接上第 295 行：补记页 83,859 → 85,117、主索引 102,863 → 103,380、份数句到二百六十份（`ff7d8cf`）；站点三页一笔，map 78,992 → 80,028、Now 22,010 → 22,041、首页 27,371 → 27,894（`4af767e`）；四份描述型台账分两支收口到十六页合计 367,897（`148de4a` / `9a2a7b2`）；新开方法页 `docs/rounds/how-a-round-works.md` 2,735（`e2b5f2e`）；建档 4,040（`9293815`） |
| 297 | 2027-01-01 | [round-297.md](round-297.md) | 索引两页接上第 296 行：补记页 85,117 → 86,390、主索引 103,380 → 104,031、份数句到二百六十一份（`0371180`），方法页入口接上两页；站点两笔 `3e4eebc` / `33dcbe4`，map 80,028 → 80,959、Now 22,041 → 22,067、首页 27,894 → 28,359；四份描述型台账分两支收口到十六页合计 369,319（`eed4ac8` / `3517ac9`）；建档 3,793（`ca09bdf`） |
| 298 | 2027-01-01 | [round-298.md](round-298.md) | 索引两页接上第 297 行：补记页 86,390 → 87,839、主索引 104,031 → 104,658、份数句到二百六十二份（`a101978`）；站点三页一笔：map 补第 297 行、到 81,837，now 四卡换 294–297、到 21,952，首页 `Latest` 补 R297 一段、到 28,780（`d0f200b`），十六页合计 370,503；四份描述型台账分两支收口（`9e21c99` / `b93fe3f`），核对单顺手订正一处「量一遂」；建档 3,719（`73e60eb`） |
| 299 | 2027-01-01 | [round-299.md](round-299.md) | 索引两页接上第 298 行：补记页 87,839 → 89,031、主索引 104,658 → 105,421、份数句到二百六十三份（`580e3f4`）；站点三页一笔，map 接上第 298 行、到 82,655，now 四卡换 295–298、到 21,864，首页补 R298 一段、到 29,174（`ec1c4ee`），十六页合计 371,627；四份描述型台账分两支收口（`3aa2112` / `6fd1634`），建档 3,303（`8d73685`）；第六节轮次表补第 298 行。 |
| 300 | 2027-01-01 | [round-300.md](round-300.md) | 整百这一轮另收一页 `three-hundred.md`（3,332 字节），将三百轮的份数、页面、一刻钟里的次序与四条判据收在一处；索引两页接上第 299 行：补记页 89,031 → 90,316、主索引 105,421 → 106,118、份数句到二百六十四份（`0364760`）；站点三页一笔，map 接上第 299 行、到 83,410，now 四卡换 296–299、到 21,733，首页补 R299 一段并接了截面页、到 29,811（`b4532da`），十六页合计 372,888；四份描述型台账分两支收口（`b8d7c9a` / `31f4b44`），建档 3,284（`a0a3be4`）；第六节轮次表补第 299 行。 |
| 301 | 2027-01-01 | [round-301.md](round-301.md) | 索引两页接上第 300 行：补记页 90,316 → 91,795、主索引 106,118 → 106,790、份数句到二百六十五份（`efeebb6`），「维护口径」另添一条「一行一轮只记当真落地的事」；站点三页一笔，map 接上第 300 行、到 84,356，now 四卡换 297–300、到 21,740，首页补 R300 一段、到 30,132（`da4f5be`），十六页合计 374,162；四份描述型台账分两支收口（`dcdfa56` / `9a2edae`），建档 3,285（`9b97aa6`）；第六节轮次表补第 300 行。另有两笔 runner 修正（`0e609ec` / `4eeb538`）：单行 `run` 段被 YAML 断在冒号加空格上。 |
| 302 | 2027-01-01 | [round-302.md](round-302.md) | 索引两页接上第 301 行：补记页 91,795 → 93,240、主索引 106,790 → 107,815、份数句到二百六十六份（`189689e`），「维护口径」另添一条「交给 Actions 的 yml，先在本机解一遍再推」；站点三页一笔，map 接上第 301 行、到 85,284，now 四卡换 298–301、到 21,782，首页补 R301 一段、到 30,633（`2956518`），十六页合计 375,633；四份描述型台账分两支收口（`4000cdb` / `32e7f59`），建档 2,997（`d459a4d`）；第六节轮次表补第 301 行。另有两处错写进了核对单：行首空白也是内容、干跑打印的长度不可当改前值。 |
| 303 | 2027-01-01 | [round-303.md](round-303.md) | 索引两页接上第 302 行：补记页 93,240 → 94,577、主索引 107,815 → 108,950、份数句到二百六十七份（`6470827`）；站点三页一笔，map 接上第 302 行、到 86,175，now 四卡换 299–302、到 21,827，首页补 R302 一段、到 31,117（`d0aec04`），十六页合计 377,053；四份描述型台账分两支收口（`6162dbe` / `eda80ab`），建档 3,063（`81d05b0`）；第六节轮次表补第 302 行。插行前将邻行也断言了一次：`</table>`、空行、下一张卡的 `class="round" href`，三处插入一回就中。 |
| 304 | 2027-01-01 | [round-304.md](round-304.md) | 索引两页接上第 303 行：补记页 94,577 → 95,947、主索引 108,950 → 109,994、份数句到二百六十八份（`e1b6771`）；站点三页一笔，map 接上第 303 行、到 87,082，now 四卡换 300–303、到 21,878，首页补 R303 一段、到 31,683（`5d896f4`），十六页合计 378,577；四份描述型台账分两支收口（`2e73145` / `0455f6b`），建档 2,901（`a27ebd9`）；第六节轮次表补第 303 行。两处错写进核对单：载荷字节与本地不等先 `cmp`、一句话里的估数按落库实测改。 |
| 305 | 2027-01-01 | [round-305.md](round-305.md) | 索引两页接上第 304 行：补记页 95,947 → 97,276、主索引 109,994 → 111,106、份数句到二百六十九份（`57ad4f2`）；站点三页一笔，map 接上第 304 行、到 88,076，now 四卡换 301–304、到 21,845，首页补 R304 一段、到 32,217（`5db4f3f`），十六页合计 380,072；四份描述型台账分两支收口（`e8bcf86` / `ee7ecde`），建档 3,136（`5f2a030`）；第六节轮次表补第 304 行。三处错写进核对单：表行数先读页面已有值、一字之差补丁字节可能全等、now 反向瘦身不是回归。 |
| 306 | 2027-01-01 | [round-306.md](round-306.md) | 索引两页接上第 305 行：补记页 97,276 → 98,618、主索引 111,106 → 112,287、份数句到二百七十份（`1d3b9f7`）；站点三页一笔，map 接上第 305 行、到 89,012，now 四卡换 302–305、到 21,807，首页补 R305 一段、到 32,808（`0aab5ae`），十六页合计 381,561；四份描述型台账分两支收口（`51f0433` / `03d50c0`），建档 2,828（`eec8dc6`）；第六节轮次表补第 305 行。三处错写进核对单：断言切片要够长、判据按结构分别定、计数不能一律要求为一。 |
| 307 | 2027-01-01 | [round-307.md](round-307.md) | 索引两页接上第 306 行：补记页 98,618 → 100,053、主索引 112,287 → 113,573、份数句到二百七十一份（`1b6b0f6`）；站点三页一笔，map 接上第 306 行、到 89,968，now 四卡换 303–306、到 21,798，首页补 R306 一段、到 33,484（`2838fe5`），十六页合计 383,184；四份描述型台账分两支收口（`5f7beba` / `d8433c3`），建档 2,836（`dc38396`）；第六节轮次表补第 306 行。这一轮没有新错，只把一条做法写进核对单：同名文件改行、不数总数。 |
| 308 | 2027-01-01 | [round-308.md](round-308.md) | 索引两页接上第 307 行：补记页 100,053 → 101,341、主索引 113,573 → 114,610、份数句到二百七十二份（`14dd4be`）；站点三页一笔，map 接上第 307 行、到 90,877，now 四卡换 304–307、到 21,807，首页补 R307 一段、到 34,038（`1339f48`），十六页合计 384,656；四份描述型台账分两支收口（`2cff7ce` / `691ecdf`），建档 3,042（`a097feb`）；第六节轮次表补第 307 行。这一轮干跑逮住一处顺序坑：同一行里两处同名，须将两段合成一整串一次换。 |

<p align="center"><img src="https://aka.doubaocdn.com/s/jjbeN5VBzH" alt="Dozens of thin upright bars on a baseline, heights creeping up to the right, the last three tipped with mint dots" width="880"></p>

<p align="center"><i>八十六根竖线，最右三十根是最近几轮补上的三十行；右边还留着空位。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/jUAK2FN8zO" alt="Dozens of thin upright glass slats on a hair-thin baseline, the rightmost five noticeably taller with mint-tinted tips" width="880"></p>

<p align="center"><i>表里一行一轮，页尾一根一片。这一轮加的五片立在最右，还不算完，往后每隔一刻钟就会再多几片。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/AGPC2jS2sc" alt="Two thin parallel baselines, the upper densely lined with hair-thin translucent glass slats, the lower carrying only two narrow plates at the far right, one mint one electric blue" width="880"></p>

<p align="center"><i>上排已密得插不进，下排只在最右并立两片——这一轮补的两行，正好是那两片。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/RzTg2Ul9Wz" alt="A row of hair-thin translucent glass slats standing on a very thin base plate, one slot deliberately left empty at the right end, two narrower plates pressed almost together beside it with mint light in the seam" width="880"></p>

<p align="center"><i>空位旁边并立两片，缝里透出薄荷绿——九十八之后的两行，就这样贴着排了进去。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/K7b5lZUC9i" alt="A hair-thin baseline carrying many translucent glass slats, three taller narrower plates standing together at the far right with mint light at their tips" width="880"></p>

<p align="center"><i>最右三片又高又窄，三根细线正好落在它们脚下——一百零一之后的三行，一次补齐。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/HihVoKmQ1J" alt="A hair-thin horizontal baseline crowded with fine ticks, three taller thin strokes added at the right end each tipped with a tiny mint dot, one long electric-blue arc sloping down to the last of them" width="880"></p>

<p align="center"><i>最右三道新刻比别的高一点，一条长弧自上方落下来，正停在最后一道上——一百零四、一百零五两行，就是那三道。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/h8Jk9yVKnd" alt="A hairline baseline carrying dozens of thin translucent glass slats standing in a row and rising toward the right, the last handful taller and lit mint, one thin electric-blue beam raking across them" width="880"></p>

<p align="center"><i>同一排竖片又长高了几片，最右那几片还透着薄荷绿——一百零六、一百零七两行就长在那儿。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/SAusKJ4hXm" alt="A hair-thin electric-blue baseline carrying a row of translucent glass slats rising steadily toward the right, the last two taller and thinner, their edges glowing mint under a pale diagonal beam" width="880"></p>

<p align="center"><i>竖片又往右多立了两片，最右那两片更高更薄——一百零八、一百零九两行就并排站在那儿。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/MR1W2f3GEZ" alt="A hair-thin electric-blue line holding a row of paper-thin translucent glass discs that grow taller toward the right, the last two tilted a little and offset from each other, their rims glowing mint" width="880"></p>

<p align="center"><i>圆片一路长高，最右两片微微抬起、彼此错开——一百一十、一百一十一两行就那样错着站好。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/54UEmcO17Q" alt="A hair-thin electric-blue baseline carrying a dense row of translucent glass slats rising toward the right, three taller thinner plates standing together at the far right with mint light at their tips, one pale diagonal beam skimming across" width="880"></p>

<p align="center"><i>最右三片又高又薄，三根细线正好落在它们脚下——一百一十二、一百一十三、一百一十四，一次补齐。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/tEnVpyIRr8" alt="A very thin translucent glass band suspended horizontally, its upper edge crowded with some twenty hair-fine parallel scores, the rightmost four longer and brighter with mint light inside their walls" width="880"></p>

<p align="center"><i>长带上的刻痕又密了一排，最右四道更长更亮——一百一十五、一百一十六、一百一十七，三道新刻刚补进表里。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/duMdnFUwUh" alt="Three hair-thin electric-blue horizontal lines in parallel, each carrying one upright glass plate at its right end, the three plates rising in height, the tallest and thinnest glowing mint at its edge" width="880"></p>

<p align="center"><i>三道细线各托一片薄片，一片比一片高——表体补到一百一十七，靠的就是这三道。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/rRD8CU4UGL" alt="Dozens of thin translucent glass slats on a hair-thin electric-blue baseline rising steadily toward the right, the last six taller and thinner with mint-lit tips" width="880"></p>

<p align="center"><i>一列薄片一路升高，最右六片是最近几轮——索引追上表，靠的是一行一行往上垫。外链为 30 天签名票据，到期需替换。</i></p>

## 每份文件固定写五段

1. **改了什么** —— 每个文件都写推前字节数 → 推后字节数
2. **为什么** —— 这一轮凭什么挑这件事，而不是另一件
3. **复核** —— 哪些页按 commit sha 拉回来 `diff` 过、哪些计数点过
4. **生图清单** —— 短链尾号、画面一句话、落在哪一处
5. **commit 表** —— 短 SHA 与一行说明

轮末附一份**待办池快照**，写明哪些做完了、哪些还欠着、哪条是工具链做不到的（blocked）。

## 约定

1. 文件名 `round-NN.md`，两位补零，一个轮次一个文件。
2. 只增不改：写进去的字节数、commit 短 SHA、当时踩的坑，都不回头美化。
3. 数字照抄当轮真实值，不估算、不四舍五入。
4. 图片一律写 CDN 短链尾号（`https://aka.doubaocdn.com/s/xxxxxxxxxx` 的末 10 位），并注明本地 `covers/` 有备份；这些链接是 30 天的签名票据，到期要换。
5. 待办池里连续三轮做不了的条目，标 `blocked` 并写清原因，不装成「进行中」。
6. 短链尾号只能从基准文件复制，不能凭记忆敲（Round 38 敲错一个字符，图直接变 404）。
7. 图库计数是四处同源：`<span id="cnt">`、页尾脚本、README、首页表述；只改一两处就会在下一轮变成新欠账（Round 40 才一次还清）。
8. 单调递增的表（轮次表、页面清单）欠两行以上就一次补完，不一轮一行地追（Round 41）；同一页连续多节无图时只补信息密度最高的那几节，留一节纯文字作节奏。
9. 同一页的图只能往前排：靠前的节是入口，不能用后面的节将图先用掉（Round 42）。
10. 引用位置不改字：索引页里引的 issue 标题、链接标题一律照原文，包括「把」「将」这类用字（Round 42 一次改错 6 条，当轮另发一 commit 改回）。
11. 轮次表补完那一轮，自己这一行必须同一次写上，不留「下轮再加一行」的口（Round 43 开工时已欠三行）。
12. 改现有句子前先 `grep` 原句用字再下手，不让 `diff` 里混进无关的用字飘移（Round 44 map 一处把→将）。
13. 整篇重推长页前，将必须保留的原句（尤其 issue 标题、他人文案）原样粘进构造稿，再改要改的地方；手打正文去碰原句，就会在 diff 里抓到第二遍同样的错（Round 45 writing 六条标题又一次把→将，多花一个复原 commit）。
14. 改多个业务仓的同一个位置时，那块文本先写成一份字面量、四处一模一样地贴入，不按仓重写；`diff` 里才会只剩“新增了同一块”这一种差异（Round 49 四篇 README）。
15. 表格内的新行要与已有行对齐到同一个前导空白：线上稿的前导空格与构造稿不同不算错——那是排版，不是内容；判断对不对只看非空白字符。（Round 52 map 五行）
16. 改一个数目字也要整篇重推时，先接受这个成本，再从四处的证据里选“最便宜的那一处先收”：四处同源（约定 7）不必同一轮全部补齐，但必须在当轮台账里写清楚还差哪一处、差多少。（Round 55 三个对、一个差一）
17. 推文件时 `sha` 一律用 `git hash-object <基准副本>` 现算，没算过的值不许填；填错会直接报 SHA mismatch。（Round 61 projects 一次）
18. 含百分号编码（`%E5%AD%90` 之类）或长串参数的 URL 一律从基准稿整段复制，不手打；这类错字往往等长，`size` 查不出来，只能按 commit 拉回逐字节 `diff`。（Round 68 LinkedIn 一处「子」被打成「孩」）
19. 重推旧文时，「把」「将」一类同义字一律按基准稿原字不动，只有新写的句子才按自己的用字习惯；旧句里的「这」尤其容易脱字。（Round 69 colophon 三处把→将、一处脱「这」，多花两个复原 commit）
20. `content` 必须是准备推送的最终全文，整篇内联，不许填占位符、文件路径或省略段；页面类文件宁可拆成两轮也别省。
（Round 72 因此把 `projects.html` 写成 31 字节残页；Round 74 在同一坑上又跌一次，`gallery.html` 只剩 2440 字节，二十秒后整页补回）

## 主台账的合并计划（待执行）

主台账现在同时装着 Round 24–35 正文、图片底库、待办池和 18 条约束。要做的是先拆分、再合并，顺序不能反：

1. 将 Round 24–31 移到 `optimization-log-archive.md` 尾部（现在的归档只到 R23）
2. 主台账只留 Round 32 起，剩下的体积预计降到 20KB 以下
3. 再将 `round-36.md` 至 `round-152.md`（一百一十七份）并进主台账

这三步要动两千多行里的两大段，风险集中，所以单独占一轮做，不和页面改动混在一起——页面改动混进来，出问题就分不清是拆错了还是写错了。第 1 步只动归档那半边，第 2 步才动主台账，两步拆成两轮做。

Round 60 开工时量过第 1 步的实际成本：R24–R31 那一段就有 24155 字节，归档再加一次就是 44KB 级的两份重推，一个手误会同时伤到两份台账。所以那一轮放回去做单页改动，拆分单独占一轮，不混。

另：主台账里的图片底库仍写 83，实际已经 105，全部已落地。到 Round 153，本地 `covers/` 已有 251 张备份，页面上公开挂着的是其中一百零五张。图库页在 Round 55 已收齐到 105（页上数字由脚本自算），主页 README 在同一轮之后也已改成 105——**四处同源至此全部对齐**。合并那一轮要将底库一并补到 105、并将待办池换成最新快照。

生图节奏：用户第 50 轮定了口径——**不刻意、适当**。缺页时才补，不为凑数而生成；每轮 0 张是允许的，但落地的图必须真进页面并备到 `covers/`。

<p align="center"><img src="https://aka.doubaocdn.com/s/WWexUgwS6X" alt="A thin translucent tray holding dozens of upright glass plates in a near-full row, one empty slot at the right lit mint" width="880"></p>

<p align="center"><i>托盘快排满了，右端还留着一格——索引不是成绩单，是下一行已经在等。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/oPp2oeqhku" alt="A very thin translucent glass tray packed with tiny upright slats, two brighter thinner ones slipping into the right end, their edges lit mint" width="880"></p>

<p align="center"><i>八十六份排在一起，右端刚插进去的几片更亮一点——一百一十八到一百二十一，就是刚塞进托盘的那四片。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/FdklENwNHg" alt="A very thin translucent glass tray packed with tiny upright slats, a short gap left at the right end where three brighter thinner plates stand together, their edges lit mint under a pale volumetric beam" width="880"></p>

<p align="center"><i>托盘快排满，右端那三片刚插进去——一百一十二到一百一十四，从此这一行也有了自己的位置。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/GFAVCAW2Y1" alt="A hair-thin electric-blue vertical axis carrying dozens of small translucent glass plates stacked upward, thinning as they rise, the top three brighter and thinner with mint light at their edges" width="880"></p>

<p align="center"><i>竖轴上横片越往上越薄，最上三片透薄荷绿——一百一十七之后，下一轮就长在最高那片上面。外链为 30 天签名票据，到期需替换。</i></p>

<p align="center"><img src="https://aka.doubaocdn.com/s/nHVbBKzLge" alt="A paper-thin translucent glass disc resting on a hair-thin electric-blue base line, its face scored with many fine concentric rings, one arc of the outermost ring glowing mint inside its wall" width="880"></p>

<p align="center"><i>圆盘刻着一圈圈同心痕，最外一段弧线内壁泛绿——八十六份围成一圈，最外那段才是最新的。外链为 30 天签名票据，到期需替换。</i></p>
