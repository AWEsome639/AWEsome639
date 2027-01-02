import os
import sys

HOME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PC = os.path.join(HOME, "docs", "publish-checks.md")
INV = os.path.join(HOME, "docs", "shortlink-inventory.md")

PC_OLD = 149734
INV_OLD = 82335
PC_NEW_EXPECT = 151753
INV_NEW_EXPECT = 82968

CH = (
    "### Round 407\n\n"
    "索引两页 `a376353`（载荷 `501f608`：`docs/ci/r407-index.py` 与 runner `.github/workflows/r407-index.yml` 同笔，`paths` 指 runner 自身路径）："
    "补记页 210,318 → 212,183（第 402 行 954 字节、第 403 行 909 字节，各连换行 955 与 910，两行插在订正条之前那一处空行上，表体数据行 252 → 254，末行第 403 行）；"
    "主索引 196,549 → 197,551（份数句改「Round 36 到 Round 402，共三百六十八份」，表体接 `| 402 |` 531 字节与 `| 403 |` 469 字节两行）。\n\n"
    "站点三页 `af87d57`（载荷 `da204f8`，runner `.github/workflows/r407-site.yml` 与载荷同笔）："
    "`map.html` 169,599 → 170,918（第 401 行 595 字节、第 402 行 654 字节，各连换行 596 与 655，两行插在 `</table>` 之前、标签随两行从第 578 行下移到 580；"
    "表后那句首句从「表已排到第 400 行」修到「第 402 行」，链尾又续 68 字节「第 401 行是 Round 405 补的，第 402 行是 Round 406 补的，」）；"
    "`now.html` 21,743 → 21,733（四张卡换到 406–403，前两张 435 与 495，新两张合起来比被挤掉的两张（940）少 10 字节，"
    "台账句五处替换逐处等长、仍是 409 字节：`round-406.md`、三百七十份、二百五十一条、二十一万二千一百八十三字节、第 403 行）；"
    "`index.html` 79,359 → 79,980（`Latest` 段续 621 字节，R405 段与 R406 段，尾句与 href 一并推到 `round-406`）。\n\n"
    "结构数照旧现量：`map.html` 的 `<tr><td>` 412 → 414（行首起始 288 → 290），「表已排到第」仍只一处，`<table` 与 `</table>` 各四处；"
    "`now.html` 卡片仍四张，序为 406–403；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。\n\n"
    "十六页合计按现量相加：508,635 → 510,565（三页 270,701 → 272,631，增 1,930：`map.html` 1,319、`now.html` −10、`index.html` 621；"
    "其余十三页一个字节没动）。这一笔是十六页合计第一次过 510,000。\n\n"
)

BULLET = (
    "- Round 407 索引与站点两笔先后落地后合到 510,565（索引 `a376353`、站点 `af87d57`）："
    "`map.html` 接上第 401、402 两行（595 与 654 字节）到 170,918，另续链尾 68 字节，表后首句修到「第 402 行」，`</table>` 随两行下移到第 580 行；"
    "`now.html` 四张卡换到 406–403、新两张 435 与 495 合起来比被挤掉的两张（940）少 10 字节、台账句五处等长仍是 409 字节，整页 −10 到 21,733；"
    "`index.html` 的 `Latest` 段续 621 字节（R405 段与 R406 段）到 79,980；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。"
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
check(HEADS(pc) == 35, "pc heads %d" % HEADS(pc))
check(pc.rstrip().endswith("这一笔是十六页合计第一次过 508,000。"), "pc last para")

pc_new = pc + CH
check(HEADS(pc_new) == 36, "pc heads new %d" % HEADS(pc_new))
check(pc_new.endswith("第一次过 510,000。\n\n"), "pc new tail")

inv_new = inv
for a, b in [
    ("时点：Round 405（2027-01-02）", "时点：Round 407（2027-01-02）"),
    ("页面合计 508,635 字节", "页面合计 510,565 字节"),
    ("| `map.html` | 169,599 | 24 | 22 |", "| `map.html` | 170,918 | 24 | 22 |"),
    ("| `now.html` | 21,743 | 26 | 24 |", "| `now.html` | 21,733 | 26 | 24 |"),
    ("| `index.html` | 79,359 | 19 | 18 |", "| `index.html` | 79,980 | 19 | 18 |"),
]:
    check(inv_new.count(a) == 1, "inv anchor %s x%d" % (a, inv_new.count(a)))
    inv_new = inv_new.replace(a, b)

inv_new = inv_new[:-1] + BULLET + "\n\n"
check(inv_new.count("Round 407") == 2, "inv 407 count %d" % inv_new.count("Round 407"))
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
