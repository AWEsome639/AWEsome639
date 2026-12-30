# Round 144 · 三个仓同时上一次装，essays 页补四个部件

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/3a6UVDEHyR" alt="四片极薄半透明玻璃页从同一个角扇开，每片只刻一道细线，最外那片边缘与内壁透薄荷绿" width="880"></p>

<p align="center"><i>四片薄页从同一个角扇开，每片只刻一道线，最外那片先透光——四个部件，每篇各写一遍。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

| 文件 | 前 | 后 | commit |
|---|---|---|---|
| `underwater-writeup/README.md` | 3390 | 4645 | `adfc8698` |
| `nfl-bdb-2027-university-track/README.md` | 3020 | 4017 | `ddd8df23` |
| 站点仓 `essays.html` | 11455 | 12873 | `5385e502` |

三处都按新 commit 回拉后 `cmp` 零差异，回执 blob 和本地 `git hash-object` 逐位相同。

## 为什么

前两轮都在收尾站点仓，业务仓的 README 停在 R138，两篇研究向的仓尤其显旧：数据都在表里，却没人讲那些数字是怎么来的。所以本轮先把两个研究仓各补一节“推的过程”。

- `underwater-writeup`：原本只有一句 Result in one line，反解那一步靠一句话包着。新增“三个常数，反解出两个矩（三步）”：先把常数预测的平方误差看成一条抛物线，再用三个基线定出顶点，最后说明平移只看均值。数字一个没改，只把它们摊开讲清。
- `nfl-bdb-2027-university-track`：补“秒表量什么，tracking 量什么”：40 码量的含起跑，tracking 量的就是峰值，所以 +0.297 比 −0.327 干净；同时把“相关都很窄”明写在本节里，和原有的“结论的边界”对得上。

`essays.html` 自 R78 起没动过，四个 essay 卡上面就是两张图与一份队列，中间缺一块“这四篇凭什么算一种写法”。本轮补“每篇的四个部件”（判断、映射、塌陷、推论），并顺手将 nav 补上 One More 与 Now、页脚补 now / one more 两条——全站十六页里，这一页是少数 nav 还停在十项的。

## 复核

- `underwater-writeup`：`diff` 只一段插入（在“想快速看懂这篇”之前），其余零改动。
- `nfl`：`diff` 只一段插入（在 `## License` 之前），英文区一个字节未动。
- `essays.html`：只三处（nav 两行插入、新节 11 行、页脚一行），其余照旧；别忘了 CSS 与 JSON-LD 都是整段照拄。
- 新写文案：无「与」、无「把」；新旧版里的「与」「把」全在别人写的旧句里，一律未改。
- 三张短链均已 `curl -sL` 回来 200，本地 `covers/` 现 237 张。

## 生图清单

| 尾号 | 画面 | 落在哪里 |
|---|---|---|
| `WXRu2Ma8u6` | 三层半透明薄片叠在一条极细基线上，最上一层边缘透薄荷绿 | `underwater-writeup/README.md` 新节末 |
| `RIz62dsFb4` | 俯视细线网格上散着极小电蓝光点，一条柔和弧线穿过去停在右端薄荷绿光点 | `nfl-bdb-2027-university-track/README.md` 新节末 |
| `3a6UVDEHyR` | 四片极薄玻璃页从同一角扇开，最外一片透薄荷绿 | `essays.html` 每篇的四个部件节末、本页页首 |

## 待办池快照

- **已清**：`underwater-writeup`、`nfl-bdb-2027-university-track` 两个研究仓的叙述；“essays.html 停在 R78、nav 只十项”这一项。
- **新账**：`sitemap.xml` 的 essays 块还没收进 `3a6UVDEHyR`（现 67 图，补上后 68）；下一轮顺手做。
- **还欠**：`map.html` 十六页改造（h1、页面清单补 onemore、轮次表补 118–143、两张图注改口、`N1QOvytcVJ` 待落地），徽章 `Map-15 pages` 与主页五入口表口径等它落地后一起改。
- **还欠**：索引第 77 行前半句、表体 122–143 行、份数改写。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（需 gh 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `adfc8698` | underwater 补“三个常数，反解出两个矩”三步 + 一图 |
| `ddd8df23` | nfl 补“秒表量什么，tracking 量什么” + 一图 |
| `5385e502` | essays 补“每篇的四个部件” + nav 补两页 + 一图 |
