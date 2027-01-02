import os
import sys

HOME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PC = os.path.join(HOME, "docs", "publish-checks.md")
INV = os.path.join(HOME, "docs", "shortlink-inventory.md")

PC_OLD = 147742
INV_OLD = 81702
PC_NEW_EXPECT = 149734
INV_NEW_EXPECT = 82335

CH = (
    "### Round 405\n\n"
    "索引两页 `309fcc5`（载荷 `0f7dd8d`：`docs/ci/r405-index.py` 与 runner `.github/workflows/r405-index.yml` 同笔，`paths` 指 runner 自身路径）："
    "补记页 208,451 → 210,318（第 400 行 957 字节、第 401 行 908 字节，各连换行 958 与 909，两行插在订正条之前，表体数据行 250 → 252，末行第 401 行）；"
    "主索引 195,548 → 196,549（份数句改「Round 36 到 Round 400，共三百六十六份」，表体接 `| 400 |` 531 字节与 `| 401 |` 468 字节两行）。\n\n"
    "站点三页 `2e7f673`（载荷 `df10734`，runner `.github/workflows/r405-site.yml` 与载荷同笔）："
    "`map.html` 168,281 → 169,599（第 399 行 595 字节、第 400 行 653 字节，各连换行 596 与 654，两行插在 `</table>` 之前、标签随两行从第 576 行下移到 578；"
    "表后那句首句从「表已排到第 398 行」修到「第 400 行」，链尾又续 68 字节「第 399 行是 Round 403 补的，第 400 行是 Round 404 补的，」）；"
    "`now.html` 21,754 → 21,743（四张卡换到 404–401，前两张 434 与 495，新两张合起来比被挤掉的两张少 11 字节，"
    "台账句五处替换逐处等长、仍是 409 字节：`round-404.md`、三百六十八份、二百四十九条、二十一万零三百一十八字节、第 401 行）；"
    "`index.html` 78,739 → 79,359（`Latest` 段续 620 字节，R403 段与 R404 段，尾句与 href 一并推到 `round-404`）。\n\n"
    "结构数照旧现量：`map.html` 的 `<tr><td>` 410 → 412（行首起始 286 → 288），「表已排到第」仍只一处，`<table` 与 `</table>` 各四处；"
    "`now.html` 卡片仍四张，序为 404–401；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。\n\n"
    "十六页合计按现量相加：506,708 → 508,635（三页 268,774 → 270,701，增 1,927：`map.html` 1,318、`now.html` −11、`index.html` 620；"
    "其余十三页一个字节没动）。这一笔是十六页合计第一次过 508,000。\n\n"
)

BULLET = (
    "- Round 405 索引与站点两笔先后落地后合到 508,635（索引 `309fcc5`、站点 `2e7f673`）："
    "`map.html` 接上第 399、400 两行（595 与 653 字节）到 169,599，另续链尾 68 字节，表后首句修到「第 400 行」，`</table>` 随两行下移到第 578 行；"
    "`now.html` 四张卡换到 404–401、新两张 434 与 495 合起来比被挤掉的两张（940）少 11 字节、台账句五处等长仍是 409 字节，整页 −11 到 21,743；"
    "`index.html` 的 `Latest` 段续 620 字节（R403 段与 R404 段）到 79,359；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。"
)


def check(cond, msg):
    if not cond:
        print("FAIL " + msg)
        sys.exit(1)


pc = open(PC, encoding="utf-8").read()
inv = open(INV, encoding="utf-8").read()

check(len(pc.encode()) == PC_OLD, "pc_old %d" % len(pc.encode()))
check(len(inv.encode()) == INV_OLD, "inv_old %d" % len(inv.encode()))
check(pc.endswith("。\n\n"), "pc tail")
check(inv.endswith("。\n\n"), "inv tail")
HEADS = lambda t: sum(1 for x in t.split("\n") if x.startswith("### Round "))
check(HEADS(pc) == 34, "pc heads %d" % HEADS(pc))
check(pc.rstrip().endswith("这一笔是十六页合计第一次过 506,000。"), "pc last para")

pc_new = pc + CH
check(HEADS(pc_new) == 35, "pc heads new %d" % HEADS(pc_new))
check(pc_new.endswith("第一次过 508,000。\n\n"), "pc new tail")

inv_new = inv
pair = [
    ("时点：Round 403（2027-01-02）", "时点：Round 405（2027-01-02）"),
    ("页面合计 506,708 字节", "页面合计 508,635 字节"),
    ("| `map.html` | 168,281 | 24 | 22 |", "| `map.html` | 169,599 | 24 | 22 |"),
    ("| `now.html` | 21,754 | 26 | 24 |", "| `now.html` | 21,743 | 26 | 24 |"),
    ("| `index.html` | 78,739 | 19 | 18 |", "| `index.html` | 79,359 | 19 | 18 |"),
]
for a, b in pair:
    check(inv_new.count(a) == 1, "inv anchor " + a)
    inv_new = inv_new.replace(a, b)

inv_new = inv_new[:-1] + BULLET + "\n\n"
check(inv_new.count("Round 405") == 2, "inv 405 count %d" % inv_new.count("Round 405"))
check(inv_new.endswith("一枚没换。\n\n"), "inv new tail")

a_bytes = len(pc_new.encode())
b_bytes = len(inv_new.encode())
print("pc_new", a_bytes)
print("inv_new", b_bytes)
if PC_NEW_EXPECT:
    check(a_bytes == PC_NEW_EXPECT, "pc expect")
if INV_NEW_EXPECT:
    check(b_bytes == INV_NEW_EXPECT, "inv expect")

if os.environ.get("DRY") == "1":
    print("DRY ok")
    sys.exit(0)

open(PC, "w", encoding="utf-8").write(pc_new)
open(INV, "w", encoding="utf-8").write(inv_new)
print("written", a_bytes, b_bytes)
