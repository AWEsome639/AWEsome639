# Round 80 · 四篇 essay 的 head，又补了两篇

日期：2026-12-30

## 改了什么

| 文件 | 推前 | 推后 | 改了什么 |
|---|---|---|---|
| `essay-gates.html` | 10290 | 11233 | 补 `twitter:title` / `twitter:description` / `twitter:image:alt`；`og:description` 由一句加厚；「三、误报的代价比漏报更大」的引语后落新图 `UIbVzW2ewj`；JSON-LD 的 description 同步加厚 |
| `essay-harness-cost.html` | 10963 | 11853 | 同上三项；`og:description` 加厚；「四、什么时候还是得换模型」的列表后落新图 `VDkKAETLaS` |

## 为什么先动这两篇

上一轮将 `essay-harness.html` 对齐时数出四篇 essay 一模一样：`twitter:card` 与 `twitter:image` 都有，`title` / `description` / `image:alt` 三项全空。转发出去只剩一张图，没标题也没一句话。

这轮挑 Gates 与 Harness-Cost 两篇：它们的 `og:description` 各自只有一句，分别写「一个人怎么知道近四百款游戏还是好的」和「工程上成立，认知上也成立」，对搜索引擎和转发卡片都太薄。两篇都按「一句判断 + 三个具体支撑」的写法加厚，新句与正文完全同口径，没添任何数字。

## 新图的位置

两篇都已有三张图（页首 hero + 两节内）。为了不让图堆在同一节里，位置选在论证刚收口的地方：

- Gates 的「误报的代价」这节引语之后：「宁可少一道门，不要一道会说谎的门」。图是一排等距门框，倒数第三道向内微弯、只有它边缘透薄荷绿。图注写「闸门说谎一次，之后每一句“过”都得重算」。
- Harness-Cost 的「什么时候还是得换模型」三条之后：一根极细横杆架在很小的支点上，一端压低、一端上扬且末端泛绿。图注写「换引擎只是加力，支点偏了，力的方向也跟着偏」。

两张都是深炭蓝近黑底、细几何线稿、大片留白，图内无任何文字字母数字。

## 又踩了一次「把」→「将」

`essay-harness-cost.html` 第一次推（`30da74c6`，11853）时，两处旧句被改了字：「把任务拆得足够碎」成了「将任务拆得足够碎」，callout 里「也只是把错误放大得更快」成了「将」。**同样是等长，`size` 一点看不出来**，靠回拉 `diff` 才现形。

`ed1d8a21` 将两处还原为「把」，blob `14b26138` 与本地对齐。这是重推漂字史里的第二十次，也是地址栏「新写用将、旧句不动」这条约定被自己违反的又一次——规矩没错，是手没听话。

## 复核

- 四份基准先核 blobs，均与台账一致：`essay-gates` `97ebc42c` 10290、`essay-harness-cost` `aaf70e0b` 10963、`essay-payoff` `efcb901a` 11193、主页 `README.md` `e5c38b07` 17571。
- `essay-gates.html` 按 commit `380f8a44` 拉回：11233 字节，blob `100c9aa8`，`diff` 只有四处预期新增（og 描述、三项 meta、一个 figure、JSON-LD 描述）。
- `essay-harness-cost.html` 按 commit `ed1d8a21` 拉回：11853 字节，blob `14b26138`，`diff` 只剩预期新增。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `UIbVzW2ewj` | 一排等距细线门框竖立暗场，倒数第三道向内微弯、只有它边缘透薄荷绿 | `essay-gates.html`「误报的代价」引语后 |
| `VDkKAETLaS` | 极细水平横杆架在小三角支点上，一端压低、一端上扬且末端一点泛绿 | `essay-harness-cost.html` 第四节列表后 |

本地 `covers/` 现 127 个文件。短链是 30 天左右的签名票据，到期要替换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `380f8a44` | essay-gates 补三项、加厚描述、落弯门图 |
| `30da74c6` | essay-harness-cost 补三项、加厚描述、落杠杆图（两处旧字误改） |
| `ed1d8a21` | 还原两处「把」，blob 对到 14b26138 |

## 待办池快照

- ✅ `essays.html`、`404.html`、`essay-harness.html`、`essay-gates.html`、`essay-harness-cost.html` 的 head 已对齐
- ⬜ `essay-payoff.html` 的三项未补、描述仍一句
- ⬜ `sitemap.xml` 未收录 `UIbVzW2ewj` 与 `VDkKAETLaS`
- ⬜ `docs/rounds/README.md` 第 79 行未补，仍写「共四十三份」
- ⬜ `writing.html`（脚本生成）nav 无 Colophon、缺 twitter 三项：blocked（第五轮）
- ⬜ 主台账 R36–R80 未写入；归档仅到 R23
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 60 轮）
