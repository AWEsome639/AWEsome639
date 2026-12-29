# Round 96 · 这一页追上四轮

日期：2026-12-30

<p align="center"><i>三只空盒子摆在台面上，只有最左那只被光照透。</i></p>

## 改了什么

`now.html` 8871 → 9804（commit `5c87dd7e`，blob `00f3d114`）：

1. 「最近四轮」从 88–91 换到 92–95，四行一句一落点，各链到对应 `round-NN.md`。
2. 两条 blocked 计数往后推：writing.html 的 head 十六轮 → 十八轮；`cad2bim-final` 的 description 七十一轮 → 七十三轮。
3. 「还欠着的」段末落一张新图 `DHGy5DRl4d`——三只空心方块，只有最左一只被斜光穿透、内部泛薄荷绿。图注写「处理掉一条才亮一格」。
4. 新增一节「这一页怎么跟上」：四行的更新规则（先将最旧一行挤出去，再将刚收尾的那一轮补进来），配图 `xJvHkFeWw4`，图注「槽里只留四片」。

` sitemap.xml` 9049 → 9795（commit `951ed676`，blob `acc31330`）：

1. map 块补上 R95 的 `1sjuSDD1bC`——上一轮欠着的那笔，页面先落图、索引后落账，这一轮补齐。
2. now 块补两张：`DHGy5DRl4d`（欠账段）与 `xJvHkFeWw4`（新节），`<image:image>` 从 30 个到 33 个，`<url>` 仍 15 个。

## 为什么这么改

这一页是唯一一页自称「会跟着轮次一起改」的页。上一轮把全站地图的账补到 94，这一页却还停在 91——一个说「改到哪儿写到哪儿」的页，落后四轮就不像话。

另外两处：blocked 计数是给将来的自己看的，不同步往后推就等于谎报；新加的一节没有任何新事实，只写「这一页怎么更新」，算是把沉默的规则说出口。

## 复核

- `now.html`：回执 size 9804、blob `00f3d114` 与本地 `git hash-object` 现算值完全一致；按 commit sha 回拉 `cmp` 输出 **NOW-IDENTICAL**。
- `sitemap.xml`：本地 9796、回执 9795，`diff` 只剩末尾换行一处差异（服务端吞掉结尾 `\n`，与前几轮同一现象），零漂字；`ElementTree` 解析通过，15 `<url>` / 33 `<image:image>`。
- 构造时自查出两处「把」写成「将」，推送前改掉，`new-now.html` 中「把」计数为 0。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `DHGy5DRl4d` | 薄玻璃台面摆三只空心线框方块，只有最左一只被斜光穿透、内部泛薄荷绿 | `now.html`「还欠着的」段末 + sitemap now 块 |
| `xJvHkFeWw4` | 极细长槽横贯暗场，槽内嵌四片薄玻璃竖片，最右一片边缘与槽底泛薄荷绿 | `now.html` 新节「这一页怎么跟上」+ sitemap now 块 |

本地 `covers/` 已收（现 146 个）。短链为 30 天签名票据，到期要换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `5c87dd7e` | now.html 最近四轮换 92–95、两条 blocked 后推、欠账段与新节各落一图（8871 → 9804） |
| `951ed676` | sitemap map 块补 R95 新图，now 块补本轮两图（9049 → 9795） |
| — | 本文件（round-96.md）单独一个 commit |

## 待办池快照

- ✅ `now.html` 的「最近四轮」跟上 92–95，两条 blocked 计数同步（拖了两轮）
- ✅ sitemap 的 map 块补上 `1sjuSDD1bC`（R95 尾账）
- ⬜ `docs/rounds/README.md` 表体停在 91，按八行一组，下次补到 96 或 99
- ⬜ `writing.html` 由脚本生成、需 `gh` 登录：blocked（第十九轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 74 轮）
- ⬜ 主台账 41KB 无局部 patch 接口，R36–R96 未写入；拆分第 1 步（R24–R31 共 24155 字节）待单独占一轮
- ⬜ 主台账图片底库仍写 83，实际 gallery 105、`covers/` 146
- ⬜ `round-95.md` 一句措辞含糊未修；`round-88/86/90` 三处日志小瑕疵保留不动
