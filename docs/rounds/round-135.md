# Round 135 · 三个小仓各补一问一节

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/lxVguqfnPf" alt="A thin transparent glass box floating in darkness, a shaft of light stopping at its right wall and spreading a faint mint glow along the pane" width="880"></p>

<p align="center"><i>光到盒壁就停了，盒子里面还是空的。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

**`onemore-privacy/README.md`** 1627 → 2449（commit `5d82f134`，blob `6f74c7cf…`）

- 新增一节 **「三个常见问题」**：为什么要网络权限（只有局域网对战、启动时账号校验）、数据存在哪（只存本机，卸载随删）、有没有第三方 SDK（只有华为 Game Service Kit）。
- 节后接新图 `lxVguqfnPf`，图注落在「光到盒壁就停了」。
- 旧句零改动：五条核心承诺、中英文链接、包名、维护者行全部原样。

**`shihai-harness/README.md`** 2110 → 3124（commit `0ccdfd59`，blob `f0439615…`）

- 新增一节 **「一次求解怎么走完」**：四步（读任务 / 推契约 / 跑求解 / 卡门禁），末句点明两个实现只换中间那一层，第 2、4 步共用。
- 节后接新图 `HprrIWYkii`，图注「四道环，四道门」。
- 上游 bench 地址、CC BY 4.0 / Apache-2.0 声明未动。

**`nfl-bdb-2027-university-track/README.md`** 2552 → 3020（commit `0ad27eef`，blob `7994ef44…`；首版 `ea067441`）

- 新增一节 **「结论的边界」** 三条：样本只有 57/73 人、留一赛季 r 落在 +0.187 到 +0.331、Bonferroni 后过不了，以及「不推翻 40 码」的定位声明。
- 首版在 +0.331 和「之间」二字之间漏了一个空格，同轮重推订正。

## 为什么

前两轮改的都是中大仓；这轮轮到三个小仓。它们原本都只有「声明 + 数字」，没一段回答读者真正会问的那一句：隐私仓缺「到底为什么要网络权限」，harness 缺「这东西怎么跑起来」，NFL 仓缺一句「这点样本量能信吗」。补的都不改数字。

## 复核

- 三个仓回拉后 `git hash-object` 和回执 blob 逐位相同（`6f74c7cf…`、`f0439615…`、`7994ef44…`）。
- `diff` 均只报插入段：privacy 加 14 行、harness 加 17 行、NFL 加 6 行，旧行零改动。
- 新句用字：未混进「与」「把」；NFL 那条 +0.331 后面的空格漏了一次，已补。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `lxVguqfnPf` | 一只极薄透明玻璃盒悬在暗场，一束光从左上掠来，到右侧盒壁停住、只沿壁面铺开一小段薄荷绿 | `onemore-privacy/README.md`；本页页首 |
| `HprrIWYkii` | 四枚极细电蓝圆环错落悬在暗场，每环右上各带一小段外引弧线，最左一枚内壁透薄荷绿 | `shihai-harness/README.md`；本页中段 |

本轮生图 2 张，已存本地 `covers/`，现 218 张。

## 待办池快照

- **已还**：`onemore-privacy`、`shihai-harness`、`nfl-bdb-2027-university-track` 三个仓的补段。
- **还欠**：主页 `README.md` 的 `Map-15 pages` 徽章、「现 195 张」「到 Round 123」两条计数；`map.html`（40192）全套十六页改造（`N1QOvytcVJ` 待落地）；索引第 77 行前半句、表体 122–134。
- **blocked**：主台账 41KB；归档只到 R23；`writing.html`（需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `5d82f134` | onemore-privacy：新增三个常见问题、一张图 |
| `0ccdfd59` | shihai-harness：新增「一次求解怎么走完」、一张图 |
| `ea067441` | nfl-bdb：新增结论的边界 |
| `0ad27eef` | nfl-bdb：数字和单位间补空格 |
