# Round 77 · 地图把欠的八行补上，首页把「每一小时」改回十五分钟

日期：2026-12-30

## 改了什么

| 文件 | 推前 | 推后 | 改了什么 |
|---|---|---|---|
| `map.html` | 26624 | 28266 | 轮次表补 69–76 八行；footer 七链补上 Colophon；表后落新图 `Erw37U4wVG` |
| 主页 `README.md` | 17400 | 17571 | 首排 `Map-13 pages` 徽章改十四；入口表「十三页」与引的节名收平；「每一小时」段改「每一刻钟」与十五分钟；数字表那一行同步；段尾落新图 `glnVDRwzkl` |
| `sitemap.xml` | 5683 | 6111 | `essay-harness` 与 `colophon` 各补第二张配图；`essay-harness`、`map.html` 的 `lastmod` 推到 12-30 |
| `docs/rounds/README.md` | 14488 | 15012 | 表体补 76、77 两行；份数四十改四十二；合并第三步推到 `round-77.md`（四十一份） |

## 为什么先做这四件

上一轮收尾时列的下一轮计划就是这三件，另外多出的那件（索引补 76）是上轮欠的——R76 只补到第 75 行，索引又欠两行。地图那张轮次表从 R57 起就停在 68，欠了八行，而站点本身已经推到 76；主页那句「每小时跑一次」与现实里的十五分钟完全对不上，而 cron 的下限早已是 900 秒。这些都不是审美问题，是页面在说假话，先把假话改成真话。

## 复核

- 三份文件都是先拉线上基准、`git hash-object` 与台账对上才动手：`map.html` 497b1d4c、`README.md` de65dc5c、`sitemap.xml` 0c704820、索引 a3dc03e7。
- 推后按 commit 拉回逐字节 `diff`：`map.html` 28266、`README.md` 17571、`sitemap.xml` 6111，三份都只差末尾换行一处；回执 `content.sha` 与本地 `git hash-object` 逐字一致（`bd95b98b`、`e5c38b07`、`4aef96f9`、`486c8dfc`）。
- 计数点：sitemap 14 个 `<loc>`、18 个 `image:loc`（原 16）；`map.html` 里 `Erw37U4wVG` 只出现 1 次；主页 `Map-14%20pages` 已生效。
- 本轮没有漂字，四份都是一次过。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `Erw37U4wVG` | 一排竖向薄板等距立着，最右八条更高更亮，末条边缘透薄荷绿 | `map.html` 轮次表之后，图注写「最右八条就是最近八轮」 |
| `glnVDRwzkl` | 细线圆环被四道短刻分成四段弧，其中一段内壁泛薄荷绿 | 主页「🕒 每一刻钟，都在动」段尾 |

两张都已热链进页面，本地 `covers/` 均有备份（目录现 121 个文件）。短链是 30 天左右的签名票据，到期要替换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `03347cba` | map.html 补八行 + footer 补 Colophon + 落图 |
| `d378e590` | 主页 README 收平「一刻钟」与十四页 + 落图 |
| `7d17ad57` | sitemap.xml 补两张配图与两个 lastmod |
| `9c9010c3` | docs/rounds/README.md 补 76、77 两行 |

## 待办池快照

- ✅ `map.html` footer 接上 Colophon；轮次表补到 76
- ✅ 主页「每小时」与「Map-13 pages」两处口径收平
- ✅ sitemap 里 `essay-harness` 新增图与 `lastmod` 补齐
- ⬜ `writing.html`（29436，脚本生成）nav 仍无 Colophon、缺 twitter 三项：要改 `tools/build_writing_index.py` 且本机 `gh` 未登录，blocked（第二轮）
- ⬜ `essays.html` 与 `404.html` 的 head 未逐页复核 twitter 五项是否齐全
- ⬜ 主台账 R36–R77 未写入，图片底库仍写 83（实际 `covers/` 121）；归档仅到 R23，R24–R31 待移入
- ⬜ 私有仓 `cad2bim-final` 缺 description：无对应接口，blocked（连续 57 轮）
