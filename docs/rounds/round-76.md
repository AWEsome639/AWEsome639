# Round 76 · 最后一篇 essay 接上 Colophon，索引补到第 75 行

日期：2026-12-30（触发于 2026-12-29T18:4x UTC 的定时轮）

## 改了什么

| 文件 | 推前 | 推后 | 改了什么 |
|---|---|---|---|
| `essay-harness.html` | 12591 | 12989 | nav 在 GitHub 之前插一行 `Colophon`；「类比塌陷的地方」末段后落新图 `9pDZfPz3AY` | 
| `colophon.html` | 11749 | 12068 | §04 台账表「现三十三份」改「现三十九份」；同节末落新图 `kmMQTI0NF8` |
| `docs/rounds/README.md` | 14277 | 14488 | 表体补第 75 行；份数「三十九份」改「四十份」；合并第三步推到 `round-75.md`（三十九份） |

改动依据：上轮台账把「四篇 essay 内页 nav 只剩 harness 一篇」写成待办；colophon §04 与索引的计数从上轮起就已落后（三十三 → 三十九、三十九 → 四十）。

## 为什么先做这三件

harness 是四篇 essay 里唯一还没在 nav 里挂 Colophon 的，挂上之后全站十四页的 nav 口径才算一致；另两件是把「记了多少轮」这个数字收平——数字落后不会自己变对，只会随着轮次越欠越多。

图上没有凑数：harness 那一篇正好讲到「脑里没有核」，空腔外壳那张是照着这句话构图的；colophon §04 讲台账拆双轨，一张「长带 + 一排短片」正对得上。

## 复核

- `essay-harness.html`：按 commit `1a8a3eb5` 拉回 `diff`，只剩一行差异——`<figure>` 前多出一个空行（服务端多吞/多留一格空行），渲染无影响，未重推。
- `colophon.html`：按 commit `a6625345` 拉回，`diff <(head -c -1 new) chk` 只剩末尾换行一处；`grep -c` 确认「现三十九份」= 1、`kmMQTI0NF8` = 1。
- `docs/rounds/README.md`：**第一次就漂了字**——第 96 行旧句「因此把 …」被我写成了「因此将 …」，等长、`size` 一点看不出来（14488 对 14488），按 commit 拉回 `diff` 才显形。第二次 commit `24199984` 改回，回执 `content.sha` = `a3dc03e7`，与本地构造稿哈希、字节数逐字相同。
- 线上：`essay-payoff` 11193、`essay-harness-cost` 10963、`sitemap` 5683 已生效；`essay-gates` 仍是 10250 旧版（Pages 构建停在 18:34:26 那次，main 上已是 10290 带 Colophon）。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `9pDZfPz3AY` | 细线多边形外壳，腔里是空的，只有内壁铺开的淡光，没有实体核 | `essay-harness.html`「类比塌陷的地方」末段后 |
| `kmMQTI0NF8` | 上面一条极长薄带，下面一排十几片短薄片，最右两三片边缘透薄荷绿 | `colophon.html` §04 末尾 |

两张均已热链进页面，并在本地 `covers/` 留了 PNG 备份（目录现 119 个文件）。短链是 30 天左右的签名票据，到期要替换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `1a8a3eb5` | essay-harness.html 接 Colophon + 落图（12591 → 12989） |
| `a6625345` | colophon.html §04 改三十九份 + 落图（11749 → 12068） |
| `0acbed0d` | docs/rounds/README.md 补第 75 行、份数改四十份（14277 → 14488，含漂字） |
| `24199984` | 同一页，把第 96 行旧句的「将」改回原文「把」，逐字节对齐 |

## 待办池快照

- ✅ 四篇 essay 内页 nav 全部接入 Colophon（R75 三篇 + 本轮 harness）
- ✅ `colophon.html` §04 计数、`docs/rounds/README.md` 第 75 行——两项已上
- ⬜ `writing.html`（29436，脚本生成）nav 仍无 Colophon、缺 twitter 三项：要改 `tools/build_writing_index.py` 且本机 `gh` 未登录，blocked（首轮记录：R75）
- ⬜ `map.html` footer 七链里仍无 colophon 链
- ⬜ 主页 `README.md`：「🕒 每一小时」与实际十五分钟不符；首排 `Map-13 pages` 仍写 13（页面已十四）
- ⬜ 主台账 R36–R75 未写入，图片底库仍写 83（实际 `covers/` 119）；归档仅到 R23，R24–R31 待移入
- ⬜ 私有仓 `cad2bim-final` 缺 description：无对应接口，blocked（连续 56 轮）
