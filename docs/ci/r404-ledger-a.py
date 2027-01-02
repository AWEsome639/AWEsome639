import os
import sys

HOME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PC = os.path.join(HOME, "docs", "publish-checks.md")
INV = os.path.join(HOME, "docs", "shortlink-inventory.md")

PC_OLD = 145743
INV_OLD = 81062
PC_NEW_EXPECT = 147742
INV_NEW_EXPECT = 81702

CH = (
    "### Round 403\n\n"
    "索引两页 `ed3d4ad`（载荷 `a5a9011`：`docs/ci/r403-index.py` 与 runner `.github/workflows/r403-index.yml` 同笔，`paths` 指 runner 自身路径）："
    "补记页 206,573 → 208,451（第 398 行 957 字节、第 399 行 919 字节，各连换行 958 与 920，两行插在订正条之前，表体数据行 245 → 247，末行第 399 行）；"
    "主索引 194,536 → 195,548（份数句改「Round 36 到 Round 398，共三百六十四份」，表体接 `| 398 |` 531 字节与 `| 399 |` 479 字节两行）。\n\n"
    "站点三页 `251d378`（载荷 `120785a`，runner `.github/workflows/r403-site.yml` 与载荷同笔）："
    "`map.html` 166,952 → 168,281（第 397 行 595 字节、第 398 行 664 字节，各连换行 596 与 665，两行插在 `</table>` 之前、标签随两行从第 574 行下移到 576；"
    "表后那句首句从「表已排到第 397 行」修到「第 398 行」，链尾又续 68 字节「第 397 行是 Round 401 补的，第 398 行是 Round 402 补的，」）；"
    "`now.html` 21,775 → 21,754（四张卡换到 402–399，前两张 445 与 495，新两张合起来比被挤掉的两张少 21 字节，"
    "台账句五处替换逐处等长、仍是 409 字节：`round-402.md`、三百六十六份、二百四十七条、二十万八千四百五十一字节、第 399 行）；"
    "`index.html` 78,108 → 78,739（`Latest` 段续 631 字节，R401 段 376、R402 段 255，尾句与 href 一并推到 `round-402`）。\n\n"
    "结构数照旧现量：`map.html` 的 `<tr><td>` 408 → 410（行首起始 284 → 286），「表已排到第」仍只一处，`<table` 与 `</table>` 各四处；"
    "`now.html` 卡片仍四张，序为 402–399；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。\n\n"
    "十六页合计按现量相加：504,769 → 506,708（三页 266,835 → 268,774，增 1,939：`map.html` 1,329、`now.html` −21、`index.html` 631；"
    "其余十三页一个字节没动）。这一笔是十六页合计第一次过 506,000。\n\n"
)

BULLET = (
    "- Round 403 索引与站点两笔先后落地后合到 506,708（索引 `ed3d4ad`、站点 `251d378`）："
    "`map.html` 接上第 397、398 两行（595 与 664 字节）到 168,281，另续链尾 68 字节，表后首句修到「第 398 行」，`</table>` 随两行下移到第 576 行；"
    "`now.html` 四张卡换到 402–399、新两张 445 与 495 合起来比被挤掉的两张（961）少 21 字节、台账句五处等长仍是 409 字节，整页 −21 到 21,754；"
    "`index.html` 的 `Latest` 段续 631 字节（R401 段 376、R402 段 255）到 78,739；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。"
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
check(HEADS(pc) == 33, "pc heads %d" % HEADS(pc))
check(pc.rstrip().endswith("这一笔是十六页合计第一次过 504,000。"), "pc last para")

pc_new = pc + CH
check(HEADS(pc_new) == 34, "pc heads new %d" % HEADS(pc_new))
check(pc_new.endswith("第一次过 506,000。\n\n"), "pc new tail")

inv_new = inv
pair = [
    ("时点：Round 401（2027-01-02）", "时点：Round 403（2027-01-02）"),
    ("页面合计 504,769 字节", "页面合计 506,708 字节"),
    ("| `map.html` | 166,952 | 24 | 22 |", "| `map.html` | 168,281 | 24 | 22 |"),
    ("| `now.html` | 21,775 | 26 | 24 |", "| `now.html` | 21,754 | 26 | 24 |"),
    ("| `index.html` | 78,108 | 19 | 18 |", "| `index.html` | 78,739 | 19 | 18 |"),
]
for a, b in pair:
    check(inv_new.count(a) == 1, "inv anchor " + a)
    inv_new = inv_new.replace(a, b)

inv_new = inv_new[:-1] + BULLET + "\n\n"
check(inv_new.count("Round 403") == 2, "inv 403 count %d" % inv_new.count("Round 403"))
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
