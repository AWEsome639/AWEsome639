# Round 49 · 2026-12-29

## 一、这一轮改了什么

四个只读参考仓的 README 顶部，统一补同一块三枚徽章行（Repo map / Site / Profile）：

| # | 仓库 | README | 改前 → 改后（字节） | commit |
|---|---|---|---|---|
| 1 | `shihai-harness` | `README.md` | 1631 → **2110** | `2ec5212f` |
| 2 | `cad2bim-task002` | `README.md` | 2565 → **3044** | `c6c7d18a` |
| 3 | `underwater-writeup` | `README.md` | 2259 → **2738** | `2cbd1878` |
| 4 | `shihai-nfl-figs` | `README.md` | 2085 → **2564** | `3f2c66ce` |
| 5 | `docs/rounds/round-49.md` | 新建 | — | 本文件 |
| 6 | `docs/rounds/README.md` | 7030 → 见下轮记录 | 索引加第 49 行 |

统一的那块：

```
<p align="center">
  <a href="https://awesome639.github.io/repos.html"><img src="https://img.shields.io/badge/Repo%20map-13%20public-3D6BFF?style=flat-square" alt="Repo map"></a>
  <a href="https://awesome639.github.io/"><img src="https://img.shields.io/badge/Site-awesome639.github.io-12D6C4?style=flat-square" alt="Site"></a>
  <a href="https://github.com/AWEsome639"><img src="https://img.shields.io/badge/Profile-AWEsome639-2C5BFF?style=flat-square" alt="Profile"></a>
</p>
```

没动的东西：四个仓的封面图、文件表、命令行示例、许可证、所有数字与技术描述。

## 二、为什么是做四个仓，而不是动大页

待办池里“主台账合并”与“各业务仓徽章色板”两项长期并列；前者连两轮被大页改动挤掉，后者从 Round 20 前就欠着。四个仓的 README 都很小（1.6–3.0KB），四篇加起来还不到主页 README 的四分之一，风险远低于一次动 41KB 主台账。

而且这四篇原来都是“只有封面、没有入口”：从 GitHub 页面看进来，读者只知道这个仓是什么，不知道这个人还有站点、还有仓库地图。三枚徽章补的就是这个缺——不是装饰，是三个出口。

色板沿用主页已经定下的两色：`3D6BFF`（电蓝）与 `12D6C4`（薄荷绿），另加 `2C5BFF`，与主页徽章行同源；全部 `flat-square`，不引入第三方统计卡（约束第 4 条）。

## 三、复核

- 四个仓各自用 `git hash-object` 本地现算 blob sha 再改，不凭记忆。
- 推后按四个 commit sha 分别拉回：2110 / 3044 / 2738 / 2564，对推前基准 `diff` **只有新增那块六行**（三个 `<a>` + `</p>` + 空行 + `<p align="center">`），没有任何改字或丢行。
- `img.shields.io` 计数：四篇各 3，无重复、无第三方域名。

## 四、本轮生图

本轮 **0 张**。这一轮做的是四个仓的入口与色板统一，不靠新图；硬塞一张新图进去会多改一处、多欠一笔（前四轮攒下的四张图还没进图库）。下一轮收图库时一并生成并落地。

## 五、没做完的，和为什么

- **主台账合并**仍未开（第三轮排到前面又被挤）。下一轮改法：先只改 20KB 归档那半边（把 R24–R31 接进归档尾），不碰 41KB 主台账；两半边拆成两轮，风险减半。
- **图库四组未建**（`i1Nw2N1BFk` / `6s6YfCvNfn` / `YG7y232Zt3` / `TltPIFTyxh`）。图库页也尚未收 Round 49 的木本身。
- `oj-solutions` 等剩余小仓未动（本轮只做了四篇），下一轮接着补。
- 私有仓 `cad2bim-final` 缺 description：**blocked**（第 44 轮）。

## 六、待办池（从高到低）

1. 归档先收 R24–R31（只动 `optimization-log-archive.md`）。
2. 图库一次建 Round 45–48 四组，并补 Round 49 的木本身。
3. 剩余小仓 README 补入口徽章（`oj-solutions`、`cad2bim-work`、`tianchi-sql-camp-notes`、`nfl-bdb-2027`、`data-science-competitions`、`onemore-privacy`）。
4. `cad2bim-final` 缺 description —— blocked。
