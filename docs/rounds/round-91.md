# Round 91 · 图上索引追上页面

日期：2026-12-30

<p align="center"><img src="https://aka.doubaocdn.com/s/je0WyHDH6a" alt="两片极薄的玻璃小方片悬在暗场里，各自被一圈发丝般的方框包住，右侧一片右下角泛薄荷绿" width="880"></p>

<p align="center"><i>两张小卡各自入框——页面上新落的图，总得在索引里也有个位置。</i></p>

## 改了什么

`sitemap.xml` 8084 → 8548（commit `14a64328`，blob `d6930c81`）。共两处新增：

1. **`now.html` 块补上 `I7HFWZtTuZ`**（上一轮 R90 刚落的第四张图），`now` 从此有 banner 与新图两枚。
2. **`map.html` 块补上 `1fyLJBUyJO`**（R89 落的轮次表尾图）。

`<url>` 仍 15 个，`<image:image>` 从 26 个到 28 个，其余十三条一字未动。

## 为什么这么改

图片 sitemap 的价值就在真；页面新落了图、索引不跟，等于自己扯自己。这两张图也是最近两轮唯一没上图索引的两张，一并补齐。

## 复核（含一次等长漂字）

首推 `cab99e4ee`（size 8548）回拉后 `diff` 发现一处漂字：`projects` 块旧句「一层**右**侧透光带」被写成「一层**石**侧透光带」——等长，size 看不出来，只能靠 diff。立刻以该 blob 作 `sha` 整个重推，得 `14a64328`，再回拉 `diff` 得字节完全相同，并用 `ElementTree.parse` 验过 XML 合法、15 `<url>` / 28 `<image:image>` 计数对上。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `je0WyHDH6a` | 两片玻璃小方片各自被发丝般的细方框包住，右侧一片右下角泛薄荷绿 | 本文件页首 |

本地 `covers/` 已收（现 140 个）。短链为 30 天签名票据，到期要换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `cab99e4e` | sitemap：now 与 map 各补一张图上索引（8084 → 8548，含一处「石/右」漂字） |
| `14a64328` | 同上收正等长漂字后整篇重推 |
| — | 本文件（round-91.md）单独一个 commit |

## 待办池快照

- ✅ 图片 sitemap 追上 R89/R90 新图
- ⬜ 分轮索引补第 89–95 行（按约定 8，等 Round 96 一次连写）
- ⬜ 主台账 41KB，无局部 patch 接口；拆分第 1 步（R24–R31 共 24155 字节）仍待单独占一轮
- ⬜ 主台账图片底库仍写 83，实际 gallery 105、`covers/` 140
- ⬜ `writing.html` 由脚本生成：blocked（第十五轮）
- ⬜ 私有仓 `cad2bim-final` 缺 description：blocked（连续 70 轮）
