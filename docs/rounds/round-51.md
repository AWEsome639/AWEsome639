# Round 51 · 2026-12-29

## 一、这一轮改了什么

再补两篇，入口徽章铺到第 9 个仓：

| # | 仓库 | 改前 → 改后（字节） | commit |
|---|---|---|---|
| 1 | `oj-solutions` | 3017 → **3496** | `06405cee` |
| 2 | `data-science-competitions` | 3675 → **4154** | `17cac15d` |
| 3 | `docs/rounds/round-51.md` | 新建 | 本文件 |
| 4 | `docs/rounds/README.md` | 7913 → 见下轮记录 | 索引加第 51 行 |

没动的东西：oj 三张成绩表（847 / 1249 / 974-984 / 3070）、洛谷 508 · 619 的封禁记录、目录约定代码块、Rsna 的 0.958 / 366 of 6,132、DrivenData 四条、三件学到的事、两版 Name That LLM 分数。

## 二、为什么

这两篇是帐号里被点开次数最可能最多的两篇：一个是刷题集（一百多道题的入口），一个是竞赛代码（数据方向面试官会看的那页）。上轮只做了三个小仓，这两个大一点但同样只缺一个入口。

od-solutions 末尾那句「本仓库由我（拾海）与奥森共同维护」是全站唯一提到“拾海”的地方，原样保留没动——那是引用与署名，不属于本轮要改的范围。

## 三、复核

ti两个仓推后按 commit sha 拉回：3496 / 4154 字节，`diff` 对推前基准只有那块六行新增，零改字；徽章各 3，无第三方域名。

顺便把一个坑记下来：`oj-solutions` 第一次推时漏传 `sha`，工具直接回「File already exists… must provide SHA」，本地上算（`git hash-object`）补上后一次成功，线上没有产生半成品。

## 四、生图

本轮 **0 张**（按用户“不刻意、适当”的口径）。四个旧图（`i1Nw2N1BFk` / `6s6YfCvNfn` / `YG7y232Zt3` / `TltPIFTyxh`）仍在等收组，图库仍是 101。

## 五、当前进度一面看

十三篇公开仓 README 里，已有 **9 篇**带上同一块入口徽章（R49 四篇 + R50 三篇 + 本轮两篇）：shihai-harness、cad2bim-task002、underwater-writeup、shihai-nfl-figs、nfl-bdb、onemore-privacy、cad2bim-work、oj-solutions、data-science-competitions。

剩下：`one-more`（自带 5 枚自制徽章，要单独收）、`tianchi-sql-camp-notes`（8781 字节，表格多）、`AWEsome639`（主页仓，已在 R48 动过）、`AWEsome639.github.io`（站点仓）。

## 六、待办池（从高到低）

1. 归档先收 R24–R31（只动归档那半边）。
2. 图库一次建 Round 45–48 四组（图片已就位，只差入页）。
3. `one-more` 与 `tianchi` 两篇的徽章处理。
4. `cad2bim-final` 缺 description —— blocked。
