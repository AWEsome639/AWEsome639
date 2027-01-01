# Round 360

2027-01-01。这一轮按六笔次序起头，但落到通道上：索引、站点、四份台账五笔的载荷与 runner 都已推进仓库，GitHub Actions 却一次也没运行，数据笔一笔未落地。本轮的真实落账因此改成两份新增档案：这份 `round-360.md` 与 `publishing-channel.md`。

## 这一轮改了什么

计划照旧六笔：索引两页接第 359 行、站点三页接第 359 行、台账 A、台账 B、建档、对账页表体补 R360 一行。

实际做的是：

- 索引载荷 `docs/ci/r360-index.py`（4,342 字节，`8cbe588`）与 runner `.github/workflows/r360-index.yml`（`0cb31e2`，另重推一次 `f5d77ac`）已入库。载荷在干净克隆上 `DRY=1` 干跑过，得补记页 168,386 → 169,656、主索引 175,021 → 176,277。
- 站点载荷 `ci/r360-site.py`（6,011 字节，`6fe0795`，与本地 `cmp` 一字不差）与 runner `.github/workflows/r360-site.yml`（`e7a94ca`）已入库。干跑得 144,296 → 145,458 / 21,809 → 21,809 / 65,134 → 65,925。
- 台账 A、台账 B、对账三笔未动笔：它们要按站点三页与索引两页落地后的现量来写，前一笔没落地，写下去就全是估数。

两份新增档案记下这一轮的实况：一份是本档，一份讲落库通道。

## 数

| 文件 | 改前 | 改后 | 增 |
| --- | --- | --- | --- |
| `docs/ci/r360-index.py` | 新建 | 4,342 | +4,342 |
| `.github/workflows/r360-index.yml` | 新建 | 543 | +543 |
| `ci/r360-site.py`（站点仓） | 新建 | 6,011 | +6,011 |
| `.github/workflows/r360-site.yml`（站点仓） | 新建 | 502 | +502 |
| `docs/rounds/round-360.md` | 新建 | 见 `git ls-tree` | — |
| `docs/rounds/publishing-channel.md` | 新建 | 见 `git ls-tree` | — |

干跑值与落地值这一轮不是一个数：干跑是脚本在干净克隆上算出来的，落地要等 Actions 真跑过一遍。**格式上先记干跑值，等数据笔落地后再按现量改**——但这一轮不改任何既有数字。

## 通道

索引 runner 是 15:05:21（UTC）推的，站点 runner 是 15:09:43 推的。等过 80 秒、再等 75 秒、再等 85 秒，三次 `git fetch` + `git ls-tree -l FETCH_HEAD` 现量，首页仓两页仍是 168,386 / 175,021，站点仓三页仍是 144,296 / 21,809 / 65,134，`git log` 里也只有 `ci:` 那几笔、没有数据提交。

判据是老一套：**只认 `git log` 里多出一笔数据提交**。runner 的 success 回执、workflow 文件推成功，都不是跑过的证据。这轮连回执都见不着——Actions 侧没有任何动静，所以准确说法是「未运行」，不是「运行失败」。

按规矩不伪造、不换渠道凑数：本轮不写「已落地」的句子，也不把干跑值当现量记进四份台账。

## 待办池

- **下一轮第一件事**：先查 Actions 是否恢复（`git log` 有没有新的数据提交），恢复了就把本轮的索引与站点两支 runner 重跑，五笔数据笔按原次序补齐。
- 若 Actions 持续不跑：唯一还通的写入通路是 `create_or_update_file` 的全文写。它对五万字节以上的文件不可用（无法逐字承载），只能写小文件，因此后续每轮改为「小文件增量」——新增档案、新增说明页、新增索引碎片页为主，不再靠 runner 改大页。
- `docs/optimization-log.md` 自 Round 36 起未搬入，仍是 42,883 / 400 行，`blocked`：每轮笔数占满预算。
- `oj-solutions`、`tianchi-sql-camp-notes`、`underwater-writeup`、`nfl-bdb-2027-university-track` 四仓仍无承载 issue，`blocked`：`issue_write` 的 create 只弹客户端表单、不落库。
- 私有仓 `cad2bim-final` 缺 description，`blocked`：需网页端补。
- `writing.html` head 三处 OG 短链，`blocked`：需后台登录。
- `map.html` 两段「表已排到第 N 行」说明近乎重复，是否收口成一段仍待定，连续多轮 `blocked`。

## 图

这一轮 0 张新生成图（连着第二百零三轮）。用户 2026-12-30 说过图片额度紧张、尽量别再生成，此后每轮只走文本与结构。页面里既有的 CDN 短链皆为三十天签名票据，到期需替换。
