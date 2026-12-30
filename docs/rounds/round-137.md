# Round 137 · 三个未动仓各补一节

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/J0G2gh5uKf" alt="一块薄玻璃板斜立着，板面三处小方孔各嵌一枚更薄方片，光从板后透过三孔铺出一小段薄荷绿" width="880"></p>

<p align="center"><i>三枚补片各落一孔。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

三个从 R132 起一直挂着没动过的仓，这轮各补一节，都插在原文结构里，不改原有段落：

| 仓 | 文件 | 字节 | commit | 新增内容 |
|---|---|---|---|---|
| cad2bim-task002 | README.md | 3044 → 4103 | `35395ae6` | 「为什么不计实例匹配」：只说体量覆盖 F1、不要求编号对位，和细碎构件占便宜的取舍 |
| shihai-nfl-figs | README.md | 2564 → 3516 | `491623c4` | 「How to read the nine figures」：九张图分三组读，数据薄处 / 主关系 / 剩下的增量和迁移 |
| data-science-competitions | README.md | 4154 → 4655 | `d88d9577` | 「分数从哪里来」：平台分不四舍五入，能复算的和只有平台结果的分开 |

三张图各落一处：`kZnWitef4a` 进 cad2bim-task002，`WKTK6mUTrr` 进 shihai-nfl-figs，`J0G2gh5uKf` 只在本页页首。

## 为什么

这三个仓挂在待办池里快二十轮了，理由一直是「没有值得写的一节」。实际上各自都有一个会被问到的问题：task002 的分数为何不计实例匹配、nfl-figs 的九张图按什么顺序看、dsc 的分数怎么和证据对上。三个答案都短，一屏就能说完，但缺了这一屏，读的人只能靠自己猜。

顺手改旧句的事故这轮又出了一次：cad2bim-task002 首推 `6d6b592a` 时，第 14 行的旧句「与其它」被写成「和其它」，回拉 diff 抓到，同轮 `35395ae6` 改回原文重推，两次都是 4103 字节，只差那一个字。

## 复核

- 三个仓都按新 commit sha 回拉，`git hash-object` 和回执 `content.sha` 逐位相同。
- diff：cad2bim-task002 只有 55a56 起十六行插入；shihai-nfl-figs 只有 66a67 起十六行插入；dsc 只有 61a62 起九行插入。旧段落零改动。
- 新句用字：无「与」、无「把」。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `kZnWitef4a` | 两片悬浮的极薄玻璃方片，下片刻满极细交叉线痕如展开的图纸，上片由细碎光点铺成，两片之间一道极细电蓝横线，右侧透出薄荷绿 | cad2bim-task002/README.md |
| `WKTK6mUTrr` | 一条极细电蓝基线等距立着九枚薄玻璃方片，每枚刻不同线痕，最右一枚边缘透薄荷绿 | shihai-nfl-figs/README.md |
| `J0G2gh5uKf` | 一块薄玻璃板斜立，板面三处小方孔各嵌一枚更薄方片，光从板后透过三孔铺出薄荷绿 | 本页页首 |

本轮生图 3 张，已存本地 `covers/`，现 222 张。

## 待办池快照

- **已还**：三个未动仓各补一节。
- **还欠**：`map.html` 十六页改造（h1、页面清单补 onemore、轮次表补 118–136、两张图注改口、`N1QOvytcVJ` 待落地）；改完再统一徽章 `Map-15 pages`。
- **还欠**：索引第 77 行前半句、表体 122–137 行、份数改写。
- **还欠**：`now.html` 导航补 One More 一项。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（需 gh 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `6d6b592a` | cad2bim-task002 首推（旧句被顺手改字） |
| `35395ae6` | cad2bim-task002 回退旧句、保留新增一节 |
| `491623c4` | shihai-nfl-figs 加九图读法一节和图 |
| `d88d9577` | data-science-competitions 加分数出处一节 |
