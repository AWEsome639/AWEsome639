# GitHub 优化台账

每一轮都真实动一下，做完记一笔：改了什么、为什么、commit、消耗了多少图。

## Round 1 · 2026-12-28

- `assets/header-dark.svg` + `assets/header-light.svg`（1280×300 主题自适应头图）
- README 重排：头图 → 徽章 → 定位 → 仓库地图 → 原有内容，事实零改动
- **commit**：`c925dd5a`、`16f05811`、`58d7123b`

## Round 2 · 2026-12-28

- 生图 12 张，统一视觉（深炭蓝 #0d0f12 / 电蓝 #3d6bff + 薄荷绿 #12d6c4）
- README 3 张封面；站点 hero + 4 张卡片封面 + 成就环 + 写作封面；og / twitter 图换分享卡
- `projects.html`（13 仓索引）、`sitemap.xml`、`robots.txt`
- **commit**：`aad8e183`、`cf000488`、`dfdc7747`

## Round 3 · 2026-12-28

- 再生 6 张；`oj-solutions` 加二叉树封面，`shihai-harness` 加工具环封面
- 新建 `gallery.html`（18 张图一页）；sitemap 登记 gallery
- **commit**：`597ddcec`、`adfd9ff8`、`f4c1c197`、`3f9d9549`、`b684bc1b`

## Round 4 · 2026-12-28

- 再生 3 张；`one-more` 竖版棋盘头图、`data-science-competitions` 排名台阶封面
- `index.html` 导航加 Gallery + Gallery 卡片；`projects.html` 同步；gallery 21 张
- **commit**：`26fff00e`、`3673ad6d`、`9e21743b`、`c1bc1b2a`、`748015c5`

## Round 5 · 2026-12-28

- 再生 5 张；四个无图小仓全部加首屏封面（nfl-bdb / underwater / tianchi-sql / shihai-nfl-figs），`cad2bim-work` 也补
- gallery 26 张
- **commit**：`284ae0e4`、`ebbffe41`、`8a137c63`、`9ca0bd3a`、`c937af57`、`9ed26d78`

## Round 6 · 2026-12-28

- 再生 3 张；`one-more` 局域网对战宽图、`oj-solutions` 第二图、`cad2bim-task002` 首图
- **commit**：`0f436f67`、`0ce5555e`、`cacb995b`、`0cd3418b`

## Round 7 · 2026-12-28

- 再生 2 张；`writing.html` 整页重写（22531 → 24883 bytes）：hero、尾部星图、导航、OG、`CollectionPage` JSON-LD；66 条笔记脚本比对 66/66
- **commit**：`faf1272f`、`f03bdef8`、`db13482c`

## Round 8 · 2026-12-28

- 第一篇独立文章页 `essay-harness.html`；gallery 26 → **33 张**；sitemap 登记
- **commit**：`6210e37f`、`3b95392c`、`5f4f1720`

## Round 9 · 2026-12-28

- 新建 `essays.html`：Published + **Queue 六条待写选题**
- `index.html` 整页重写（10446 → 11080 bytes）：导航加 Essay、新增 Essay 卡片、**“18 covers”→“33 covers”**
- 脚本比对：48 个链接零删除、只多 3 个；数字全一致
- **commit**：`32639d05`、`adba6e17`、`042cc8f1`

## Round 10 · 2026-12-28

- **Essay 002**：`essay-harness-cost.html`（《改 harness 比换模型便宜》）；`essays.html` 两篇，sitemap 7 条
- `data-science-competitions` README 第二封面（分层柱阵）
- **commit**：`d305d6cc`、`7a90fc17`、`eafeda2e`

## Round 11 · 2026-12-28

**做了什么**

- `shihai-harness` README 加 **第二张封面**：一条长构件穿过校验环、环上刻度被点亮 —— 正好对应仓里 `contract.py` / `selfcheck.py` 那两个门槛
- `onemore-privacy` README 加 **首张封面**：一个封闭空盒，外部光线在边界处停下（“不收集、不上传”的视觉注解）
- `index.html` 重写（11080 → 11199 bytes）：Essay 区块从“essay 001 / 6 more queued”改成 **两篇并列**（001 类比 / 002 成本账）+ “5 more queued”，导航 `Essay` → `Essays` 指向索引

**为什么**

- `shihai-harness` 之前只靠一张“工具环”做头图，但它真正的主张是“契约 + 自检”，而不是“工具很多”；第二张图把主张说清楚
- `onemore-privacy` 是账号里唯一一个没有任何图的仓，又恰好承担“干净”这个叙事，空盒图是成本最低的说服力
- 首页 Essay 卡已与事实不一致（只有 001 却写 6 条排队），且缺 002 入口；这类“页上与事实不符”必须优先修

**commit**：`1cde8a6b`（shihai README）、`cf6f19b5`（privacy README）、`d7f9db95`（home Essay 区块）

**脚本校验**：链接 diff 仅两处变化（导航 `Essay`→`Essays`、新增 002 链接），其余无删除；84 / 3.7% / 121 / 17-17 / 355 / 394 / 420 / 66 / 33 covers 全部一致，“18 covers”已为 0

**本轮生图 2 张**：`v0HWjkDTVc`（校验环）、`G9RlvyIN62`（空盒边界）

---

## 图片底库（短链尾号）

`zyWWJFkLji` `z8X42HNy7g` `JuZ9UkJ5Hr` `ZjuOrI2wKL` `JT3U2Ed3Bg` `duTqhcYADo` `wUiolFZis6` `C1esD1A2tU` `LZt0WXjYko` `xYYdE8pdOI` `XmdnY1gD9s` `PWK3Y1HMBZ` `n0mDD2uclM` `m0pDgGEAIY` `4rO2XyjXKV` `Bifnt82Lpm` `N8V2ox3JPF` `G1xUUb2byt` `a9kAVzuZ0M` `mwTO903sML` `wTuX2XeD63` `bOjJHRM4od` `kMVnUauTYR` `3cudxCqHi9` `bqPZnV0tvH` `2IbPEfJKUu` `MavLqkuol7` `SrzoVPv8Oz` `p6CyM8mGBB` `CK7S3KonNp` `t5TIJfuCx7` `WoW3RpWSap` `SredCHoAyA` `tBtrpKuUpb` `9HJOe734Z8` `ypcIrUoDYu` `ZlHqk2R0nA` `wDy05oN9De` `v0HWjkDTVc` `G9RlvyIN62`

> 短链为短期签名票据，到期需替换；本地 `covers/<尾号>.png` 有全套备份。

---

## 待办池（从高到低）

1. `gallery.html` 落后 6 张（33 → 应 39）：9HJOe734Z8 / ypcIrUoDYu / ZlHqk2R0nA / wDy05oN9De / v0HWjkDTVc / G9RlvyIN62
2. `projects.html` 导航补 `Essays`，与首页一致
3. `writing.html` 页头加一行指向 `essays.html`，把“工程笔记”与“文章”分开
4. Essay 003（355 款游戏的验收闸门）——接 `one-more` issue #3 / #4
5. `tianchi-sql-camp-notes` 第二张图（README 8301 bytes，需整篇重推）
6. 各仓 README 徽章风格不统一
7. 私有仓 `cad2bim-final` 缺 description（**工具链做不到**，已连续 8 轮 blocked）
8. 三个 `cad2bim-best*` / `-final` 私有仓内容重复，可合并归档（需仓库主人确认）

## 约束

- 不改已发布的事实、数字、外链；只动结构、排版、视觉与新增内容
- 不删仓库、不改私有仓代码、不动业务代码逻辑
- 不引入第三方统计卡、访客计数器；徽章只用 shields.io
- 图片无法用 API 上传二进制，只能用 CDN 短链热链（30 天签名票据，到期需替换）
- 每轮至少 1 个 commit；无需顾虑提交噪音与页面重量
- 大文件（如 writing.html / index.html）重写后必须用脚本比对链接与数字，防止手滑改字
