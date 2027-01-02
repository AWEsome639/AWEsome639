import os
import sys

HOME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RM = os.path.join(HOME, "docs", "reading-map.md")
NA = os.path.join(HOME, "docs", "site-nav-audit.md")
SU = os.path.join(HOME, "docs", "rounds", "sums-audit.md")
PC = os.path.join(HOME, "docs", "publish-checks.md")
INV = os.path.join(HOME, "docs", "shortlink-inventory.md")

RM_OLD = 123806
NA_OLD = 80763
SU_OLD = 7621
RM_NEW_EXPECT = 124364
NA_NEW_EXPECT = 81589
SU_NEW_EXPECT = 7694


def check(cond, msg):
    if not cond:
        print("FAIL " + msg)
        sys.exit(1)


pc_n = len(open(PC, encoding="utf-8").read().encode())
inv_n = len(open(INV, encoding="utf-8").read().encode())
check(pc_n > 147742 and inv_n > 81702, "A must run before B: %d %d" % (pc_n, inv_n))
PC_STR = "{:,}".format(pc_n)
INV_STR = "{:,}".format(inv_n)

RM_CH = (
    "Round 405 索引与站点各一笔（索引 `309fcc5`、站点 `2e7f673`）："
    "补记页 208,451 → 210,318、主索引 195,548 → 196,549，表体止于第 401 行、表行二百五十二条，份数句到三百六十六份；"
    "站点三页到 169,599 / 21,743 / 79,359（`now.html` 净减 11 字节，全在四卡，台账句五处等长仍是 409 字节），十六页 508,635（第一次过 508,000）；"
    "这一笔同时将五份描述型台账推到 R405 截面，其中核对单到 " + PC_STR + "、短链总账到 " + INV_STR + "，另三份随本页同笔换值。"
)

NA_CH = (
    "Round 405 索引与站点两笔（索引 `309fcc5`、站点 `2e7f673`）："
    "`map.html` 接上第 399、400 两行（595 与 653 字节）到 169,599，表后那句的首句也从「表已排到第 398 行」修到「第 400 行」、链尾续 68 字节，`</table>` 随两行下移到第 578 行；"
    "`now.html` 四张卡换到 404–401，新两张 434 与 495、被挤掉的两张合计 940，整组 −11，台账句五处替换逐处等长、仍是 409 字节，整页 −11 到 21,743；"
    "`index.html` 的 `Latest` 段续 620 字节到 79,359，尾句与 href 一并推到 `round-404`；"
    "十六页合计 506,708 → 508,635，短链三列仍 267 / 232 / 171。"
)

rm = open(RM, encoding="utf-8").read()
na = open(NA, encoding="utf-8").read()
su = open(SU, encoding="utf-8").read()
check(len(rm.encode()) == RM_OLD, "rm_old %d" % len(rm.encode()))
check(len(na.encode()) == NA_OLD, "na_old %d" % len(na.encode()))
check(len(su.encode()) == SU_OLD, "su_old %d" % len(su.encode()))

for a, b, n in [
    ("（Round 403）", "（Round 405）", 1),
    ("| `index.html` | 78,739 | `251d378` |", "| `index.html` | 79,359 | `2e7f673` |", 1),
    ("| `map.html` | 168,281 | `251d378` |", "| `map.html` | 169,599 | `2e7f673` |", 1),
    ("| `now.html` | 21,754 | `251d378` |", "| `now.html` | 21,743 | `2e7f673` |", 1),
    ("| 195,548 字节 | 一轮一行，表体止于第 398 行 |", "| 196,549 字节 | 一轮一行，表体止于第 400 行 |", 1),
    ("208,451 字节，表行二百五十条（含表头两行，数据 153–399", "210,318 字节，表行二百五十二条（含表头两行，数据 153–401", 1),
    ("第六节 | 表体止于第 398 行 |", "第六节 | 表体止于第 400 行 |", 1),
    ("（147,742 字节）", "（" + PC_STR + " 字节）", 1),
    ("（81,702 字节）", "（" + INV_STR + " 字节）", 1),
]:
    check(rm.count(a) == n, "rm anchor %s x%d" % (a, rm.count(a)))
    rm = rm.replace(a, b)
check(rm.endswith("。\n\n"), "rm tail")
rm = rm[:-1] + RM_CH + "\n\n"
check(rm.count("Round 405") == 2, "rm 405 %d" % rm.count("Round 405"))
print("rm 2e7f673", rm.count("`2e7f673`"), "251d378", rm.count("`251d378`"), "3c4f348", rm.count("3c4f348"))

for a, b, n in [
    ("| `index.html` | 78,739 | 16 | — |", "| `index.html` | 79,359 | 16 | — |", 1),
    ("| `map.html` | 168,281 | 12 |", "| `map.html` | 169,599 | 12 |", 1),
    ("| `now.html` | 21,754 | 11 |", "| `now.html` | 21,743 | 11 |", 1),
    (
        "，R403 补第 397 行（记 R401）与第 398 行（记 R402）） |",
        "，R403 补第 397 行（记 R401）与第 398 行（记 R402），R405 补第 399 行（记 R403）与第 400 行（记 R404）） |",
        1,
    ),
    (
        "R403 复算 506,708（三页净涨 1,939：`map.html` 1,329、`now.html` −21、`index.html` 631）。",
        "R403 复算 506,708（三页净涨 1,939：`map.html` 1,329、`now.html` −21、`index.html` 631）。"
        "R405 复算 508,635（三页净涨 1,927：`map.html` 1,318、`now.html` −11、`index.html` 620）。",
        1,
    ),
]:
    check(na.count(a) == n, "na anchor %s x%d" % (a, na.count(a)))
    na = na.replace(a, b)
check(na.endswith("。\n\n"), "na tail")
na = na[:-1] + NA_CH + "\n\n"
check(na.count("Round 405") == 1, "na 405 %d" % na.count("Round 405"))

ROW = "| R405 | `2e7f673` | 79,359 | 169,599 | 21,743 | 508,635 | 508,635 | 0 |"
OLD_ROW = "| R403 | `251d378` | 78,739 | 168,281 | 21,754 | 506,708 | 506,708 | 0 |"
check(su.count(OLD_ROW) == 1, "su anchor %d" % su.count(OLD_ROW))
su = su.replace(OLD_ROW, OLD_ROW + "\n" + ROW)
check(su.count("R405") == 1, "su 405")

print("rm_new", len(rm.encode()))
print("na_new", len(na.encode()))
print("su_new", len(su.encode()))
if RM_NEW_EXPECT:
    check(len(rm.encode()) == RM_NEW_EXPECT, "rm expect")
if NA_NEW_EXPECT:
    check(len(na.encode()) == NA_NEW_EXPECT, "na expect")
if SU_NEW_EXPECT:
    check(len(su.encode()) == SU_NEW_EXPECT, "su expect")

if os.environ.get("DRY") == "1":
    print("DRY ok")
    sys.exit(0)

open(RM, "w", encoding="utf-8").write(rm)
open(NA, "w", encoding="utf-8").write(na)
open(SU, "w", encoding="utf-8").write(su)
print("written")
