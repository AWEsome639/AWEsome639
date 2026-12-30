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

Round 36 到 Round 152，共一百一十七份。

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
