# Round 68 · 2026-12-30

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/index.html` | 15463 | 15652 | `98ebb776` / `be33efe5` |

五处，一次推：

1. `.latest` 从 R66 的“建第十页”换成本轮实事：第 67 轮把 404 的 OG 与清单收平、分轮索引补到第 66 行；第 66 轮给出 Colophon 的入口与卡片。
2. `Eyt6UVKUTq` 那条 strip 的图注：「十三个页面」→「十四个页面」，页头“带着 Map、Repos”→“带着 Map、Repos 与 Colophon”。
3. Map 卡正文 `Thirteen pages` → `Fourteen pages`。
4. `YG7y232Zt3` 那条 strip 的图注：去掉“拆成十五行”这个已经不对的数，只留“左边一列入口页，右边四篇长文、兜底页与两行附件”。
5. Colophon 卡之后新开一条 strip，落本轮新图：十四片竖板一根基准线上排开。

## 为什么

全是“自己欠下的数”：首页三处还停在三页之前——Map 卡写 Thirteen、strip 图注写十三、作品清单图注写“十五行”（map 的 §05 实际只有十三行）。数字错一处会一直错下去，因为没人会回头数一遍。所以这轮只做一件事：把“十四页”这个口径在首尾全部收平，并在新开的那条 strip 里把十四片竖板直接当图用——图本身就是口径。

## 踩的坑

第一次推（`98ebb776`）整篇 15652 字节、`size` 与构造稿一致，但 blob sha 不同（`abeb672e` vs `12c977fa`）。按 commit 拉回与构造稿 `diff`，只差一处：LinkedIn 的百分号编码 `%E5%AD%90`（子）被我手打成 `%E5%AD%A9`（孩）。两串等长，所以 size 看不出来，sha 看得出来。当轮第二个 commit（`be33efe5`）整篇重推改回，回执 sha 与构造稿逐字相同。

新规矩补进约定 18：**含百分号编码的 URL 不从手打，从基准稿整段复制**。

## 本轮生图

1 张（`MfA2c9XMt7`，2048×1152）：深炭蓝底，一条极细电蓝水平基准线上等距立着十四片极薄半透明玻璃竖板，靠右数第三片的边缘与底缝透薄荷绿，左上斜落体积光。落首页 Colophon 卡片之后的 strip，本地备到 `covers/MfA2c9XMt7.png`（2399433 字节）。`covers/` 现 109 个文件。

## 复核

- 基准稿从 raw 拉：`index.html` 15463，`c9dc7625…`，与台账记录一致后动手。
- 构造稿现算 `12c977fa…`，最终回执 `content.sha` 逐字相同、`size` 同为 15652；按 commit `be33efe5` 拉回与构造稿 `diff` BYTE_SAME。
- 线上 `/` 200。

## commit 表

| 短 SHA | 说明 |
| --- | --- |
| `98ebb776` | 首页十四页口径收平 + 新 strip（含一处手误） |
| `be33efe5` | 修正 LinkedIn 短链里一个字节 |
| 本轮此文件 | `round-68.md` |

## 待办池（变动）

- 划掉：`index.html` 的 “Thirteen pages”、strip 图注「十三页」与「十五行」。
- 新开出：约定 18（百分号编码 URL 一律整段复制）。
- 仍在：`map.html` 缺 twitter 三项、§05 仍十三页、§06 轮次表止于 57；`writing.html` 缺 twitter 三项（脚本生成）；主台账 R36–R68 未写入、底库仍写 83；归档第一步（24155 字节）；主页 README 的「🕒 每一小时」文案与实际十五分钟不符；十三个页面的 nav 多数未指向 colophon。
- blocked：私有仓 `cad2bim-final` 缺 description（MCP 无此接口，连续 50+ 轮）。

## 下一轮

`map.html` 一次动到底：§05 清单补 colophon 一行（十三 → 十四）、§06 轮次表补 58–68 十一行、head 补 twitter 三项，一次重推。

> 外链声明：页内所有图片均为 `aka.doubaocdn.com` 签名短链，有效期约 30 天，到期需逐张替换。
