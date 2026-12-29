# Round 66 · 2026-12-30

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/index.html` | 14530 | 15463 | `f06597ac` |
| `AWEsome639.github.io/README.md` | 4466 | 4685 | `6bc945e3` |

### 首页（四处，一次推完）

1. `nav.links`：Repos 之后加一枚 `Colophon`（十四个链接）。
2. `.latest`：从停在 R61–62 的旧提示换成这一页的来历——第 64 轮建、第 65 轮接入 404 页与 sitemap、本轮补上入口；尾行带 round-65 与 round-66 两份分轮记录。
3. 新增 `<h2>Colophon</h2>` + 一张卡片，配本轮新图，放在 Map 节之后、“Elsewhere”之前。
4. “Elsewhere”卡片里补一条 `Colophon · 这一站怎么长出来的`。

### 站点仓 README

- `Thirteen pages` → `Fourteen pages`；页面清单里插入 `colophon.html` 一条；`404.html` 的“handed thirteen live ones” → `fourteen`；手写文件集补 `colophon`；`sitemap.xml` 声明 `thirteen URLs` → `fourteen`。

## 为什么

上两轮把 colophon 建好、接进了 404 页与 sitemap，但首页与站点仓 README 都还没提到它——“建了一页但没人看得到”，比没建更芒。首页是入口密度最高的地方，且本来就靠 `.latest` 一条带读者去看最新改动，所以这四处一次做完：导航、提示条、卡片、链接卡片。README 那边则是给以后看仓的人一张真清单，“十四页”这个数从此到四处统一。

## 本轮生图

1 张（`3sUAUFtF0v`，2048×1152）：五片极薄半透明玻璃片悬空错落成阶梯状、每片细电蓝勾边、最低一片的接缝与内壁透薄荷绿，左上斜落体积光。放首页 Colophon 卡片，本地备到 `covers/3sUAUFtF0v.png`（2.6MB）。选阶梯而不选又一次“叠页”，是因为 colophon 讲的就是“一期一期往上加”。

## 复核

- 两份基准稿均从 raw 拉：`index.html` 14530（`13c8e9ea…`）、站点仓 `README.md` 4466（`8f629142…`），均与已记录的线上哈希一致后才动手。
- `index.html`：本地构造稿现算 `c9dc7625…`，与回执 `content.sha` 逐字相同、`size` 同为 15463；再按 commit `f06597ac` 拉回与基准 `diff`，只出现四处预期新增（导航一行、`.latest` 三行换新、卡片十一行、Elsewhere 一行）。万五字节里其余一个字符未漂。
- 站点仓 `README.md`：本地 `7ecd8187…` 与回执逐字相同、`size` 同为 4685，四处替换全中。

## 待办池（变动）

- 划掉：首页 `.latest` 停在 R61–62；站点仓 README 仍写十三页/十三条 sitemap；colophon 在首页没有入口。
- 新开出：`map.html` 的 §05 页面清单（十三行）与 §06 轮次表（止于 57）都要跟；`writing.html` 同理；剩下十二页的 `nav` 还没指到 colophon。
- 仍在：`docs/rounds/README.md` 索引停在 61 行（R62–R66 五行未补，份数仍写二十六）；主台账 R36–R66 未写入、底库仍写 83（实际 106 在 gallery）；归档第一步（L7–L248、24155 字节）；主页 README “🕒 每一小时”文案与实际间隔不符；七张旧图（R31–R33）未以卡片交付。
- blocked：私有仓 `cad2bim-final` 缺 description（MCP 无此接口，连续 50+ 轮）。

## 下一轮

先把 `docs/rounds/README.md` 索引一次补到 66 行（五行一起补、份数改三十一），再动 `map.html` 的页面清单加 colophon 那一行。

> 外链声明：页内所有图片均为 `aka.doubaocdn.com` 签名短链，有效期约 30 天，到期需逐张替换。
