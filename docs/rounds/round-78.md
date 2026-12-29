# Round 78 · essays 的 head 补齐了，也踩了一次 22 字节

日期：2026-12-30

## 改了什么

| 文件 | 推前 | 推后 | 改了什么 |
|---|---|---|---|
| `essays.html` | 10918 | 11455 | head 补上 `twitter:image:alt`（原只有四项 twitter，比 404 少这一项）；「How to read them」四条之后落新图 `UiEVL94LMM` |
| `docs/rounds/README.md` | 15012 | 15238 | 表体补第 78 行；份数四十二改四十三；合并第三步推到 `round-78.md`（四十二份） |

## 为什么先做这两件

上轮的待办池里第一条列着的就是「`essays.html` 与 `404.html` 的 head 未逐页复核 twitter 五项」。拉回两份稿子一数：`404.html` 五项齐全，`essays.html` 只有四项，缺的正是 `twitter:image:alt`——有图却没有给图配一句说明，转发卡片上是空白的。这件事五分钟能收，先收。

## 事故：一次 22 字节

第一次推 `essays.html` 时，`content` 被我写成了一个 shell 表达式，没展开就直接送上了服务端。回执是 `size: 22`——仓库里的 `essays.html` 一度只剩 22 字节，整页一度没了。二十秒后按本地构造稿整篇内联重推，回执 `4cc8a577`、`size: 11455`，与本地 `git hash-object` 逐字一致，页面补回。

同一类失误在 `docs/rounds/README.md` 上又轻了一回：整篇重推时把「拆分单独占一轮」打成了「拆分单占一轮」，差 3 字节（15235 对 15238）。这次靠 `size` 看出来了，补回「独」之后哈希对到 `ea1f3816`。

这条已进约定 20 的条头：`content` 只能是最终全文本身，不许是路径、不许是表达式。

## 复核

- 两份基准先拉回核 blobs：`essays.html` `c8bd0de9`（10918）、`docs/rounds/README.md` `486c8dfc`（15012），与台账一致。
- `essays.html` 推后按 commit `739693f9` 拉回：11455 字节，`diff` 退出码 0（逐字节相同），blob `4cc8a577` 与回执一致。
- `docs/rounds/README.md` 推后按 commit `e2f9b48a` 拉回：15238 字节，blob `ea1f3816` 与回执一致（`raw/.../main` 当时仍回 15012，属 CDN 缓存滞后）。
- 计数点：`essays.html` 的 twitter 项由四项变五项；该页 `UiEVL94LMM` 只出现 1 次；索引表体共四十三行。

## 生图清单

| 尾号 | 画面 | 落在哪 |
|---|---|---|
| `UiEVL94LMM` | 一条细基线上立四根薄杆，倾角各不相同，四条细线交在同一个泛薄荷绿的刻度点 | `essays.html` 读法四条之后，图注写「顺序不是唯一的路，轴只有一根」 |
| `RduyTkNjyT` | 同上构图的初版，线下方带四个字母 | 未落地：违「图内无字母」，仅存 `covers/` 备查 |

本地 `covers/` 现 123 个文件（新增 `UiEVL94LMM.png` 1114166 字节、`RduyTkNjyT.png` 1404734 字节）。短链是 30 天左右的签名票据，到期要替换。

## commit 表

| 短 SHA | 一行说明 |
|---|---|
| `31dd4d8d` | essays.html 首次推（误成 22 字节，已废） |
| `739693f9` | essays.html 整页复原（twitter:image:alt + 四杆共线图） |
| `8f7f215d` | docs/rounds/README.md 补第 78 行（漏一个「独」） |
| `e2f9b48a` | 补回「独」，哈希对到 ea1f3816 |

## 待办池快照

- ✅ `essays.html` head 补齐 twitter 五项（逐页数过，只剩 `writing.html` 尚未）
- ✅ 索引补上第 78 行、份数推进一步
- ⬜ `writing.html`（29436，脚本生成）nav 无 Colophon、缺 twitter 三项：需改 `tools/build_writing_index.py` 且本机 `gh` 未登录，blocked（第三轮，按约定标 blocked）
- ⬜ 主台账 R36–R78 未写入，图片底库仍写 83；归档仅到 R23，R24–R31 待移入
- ⬜ 四篇 essay 内页的 `twitter:title` 未逐页确认；`essay-harness.html` 的 `og:description` 偏薄
- ⬜ 私有仓 `cad2bim-final` 缺 description：无对应接口，blocked（连续 58 轮）
