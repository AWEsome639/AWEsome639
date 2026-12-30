# Round 130 · now 页追上四轮

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/Q8f3m6fDGV" alt="Four thin translucent glass panes standing evenly spaced on one hairline, each slightly taller and thinner to the right, the rightmost edged in mint" width="880"></p>

<p align="center"><i>四片在同一道线上站齐，一片比一片高、一片比一片薄——四行就这么站成一列。外链为 30 天签票，到期需替换。</i></p>

## 改了什么

`AWEsome639.github.io/now.html` 16805 → 17868（commit `e5822e2c`，blob `12ce7991…`）：

- **最近四轮整块换掉**：121–124 换成 **126 / 127 / 128 / 129**。四行分别记新建专页、sitemap 收页、首页和 404 接页、repos 接页——正好将 onemore 这条线从出生落到第四个入口。
- **台账句追到最新**：`round-124.md` → `round-129.md`。这句只写文件名、不写总份数，因为份数每轮都变、文件名只在下一轮才过期一回。
- **「这个站」那条**：十五页正文 → 十六页正文。全站第五个写明十六页的页（index、404、repos 已在前三轮完成）。
- **head description**：「十五个入口」→「十六个入口」。
- **还欠着三条的计数**：writing 三十七 → 四十一、cad2bim-final 九十二 → 九十六，按四轮一轮加一推。
- **两张新图**：`Q8f3m6fDGV` 接在最近四轮四条之后（图注落在「四片站成一列」）；`v1ZFDnzUjQ` 接在还欠着那张之后（图注落在「缝里透出的绿就是还没补上的那一格」）。
- `img` 19 → 21。

## 为什么

这一页的规矩是「四行之外不写预测」，代价是它比别页老得快：R129 已上线，它却还停在 124。R128/R129 将新页接进首页、404、repos 之后，这一页是最后一个还在用十五页口径的正文页，顺手也改平了。

原计划是这轮动 `map.html`（h1 十六页、§03 补 onemore、轮次表 118–128 十一行）。那一份 40192 字节、128 行表格，一次重推的输出量比这一页大两倍有余，且表格逐行抄容易静默丢半句；这一轮先将它让出来，下一轮专心做它，不和别的页搭在一块推。

## 复核

- 首推回执 size 17868、blob `12ce7991…`；按 commit sha 回拉，`git hash-object` 逐位相同。
- 和旧版逐行 `diff`：只有七处（head 一行、四件在动两行、最近四轮四行、新增四行 figure、还欠着两行、新增五行 figure），无漂字、无丢句、无丢图。
- 新写的句子已按用字规矩改过（本页无新增「与」「把」）；页面内剩下 3 处「与」全是旧句（写作和认证那行两处、索引那行一处）。
- 尾字节是换行，和旧版一致。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `Q8f3m6fDGV` | 一道极细电蓝基线上等距立着四片半透明玻璃薄板，从左到右逐片增高变薄，最右一片片顶片缘透薄荷绿，左上极淡斜向体积光 | 本页页首；now 页最近四轮节末 |
| `v1ZFDnzUjQ` | 一片极薄玻璃方板竖立、脚边一片更矮的同类薄板微微错开，缝里透一小段薄荷绿，脚下一道极短电蓝细线，右上淡蓝体积光 | now 页还欠着节末 |

两张已备到本地 `covers/`，现 210 个。`Q8f3m6fDGV` 在本页和 now 页各用一次，按记录页和落地页并存的惯例记一笔。

<p align="center"><img src="https://aka.doubaocdn.com/s/v1ZFDnzUjQ" alt="One thin translucent glass panel standing upright with a shorter pane offset at its foot, a narrow slit between them glowing mint" width="880"></p>

## 待办池快照

- **已还**：now 页四行停在 124（本轮）；十六页口径在 index、404、repos、now 四处已统一。
- **还欠**：`map.html`（40192）的 h1「十五页」、§03 页面清单缺 onemore、轮次表止于 117（118–129 十二行）、轴图图注；主页 README 徽章 `Map-15 pages`；索引表体第 77 行半句；`sitemap.xml` 还差本页两张新图。
- **blocked**：主台账 41KB（无局部 patch）；归档只到 R23；`writing.html`（脚本生成，需 `gh` 登录）；`cad2bim-final` 缺 description。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `e5822e2c` | now 页：最近四轮换 126–129、台账句改指 round-129、十六页口径、两张新图 |
