import os
import sys

HOME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RM = os.path.join(HOME, "docs", "reading-map.md")
NA = os.path.join(HOME, "docs", "site-nav-audit.md")
SU = os.path.join(HOME, "docs", "rounds", "sums-audit.md")
PC = os.path.join(HOME, "docs", "publish-checks.md")
INV = os.path.join(HOME, "docs", "shortlink-inventory.md")

RM_OLD = 123274
NA_OLD = 79937
SU_OLD = 7548
RM_NEW_EXPECT = 123806
NA_NEW_EXPECT = 80763
SU_NEW_EXPECT = 7621


def check(cond, msg):
    if not cond:
        print("FAIL " + msg)
        sys.exit(1)


pc_n = len(open(PC, encoding="utf-8").read().encode())
inv_n = len(open(INV, encoding="utf-8").read().encode())
check(pc_n > 145743 and inv_n > 81062, "A must run before B: %d %d" % (pc_n, inv_n))
PC_STR = "{:,}".format(pc_n)
INV_STR = "{:,}".format(inv_n)

RM_CH = (
    "Round 403 索引与站点各一笔（索引 `ed3d4ad`、站点 `251d378`）："
    "补记页 206,573 → 208,451、主索引 194,536 → 195,548，表体止于第 399 行、表行二百五十条，份数句到三百六十四份；"
    "站点三页到 168,281 / 21,754 / 78,739（`now.html` 净减 21 字节，全在四卡，台账句五处等长），十六页 506,708（第一次过 506,000）；"
    "这一笔同时将五份描述型台账推到 R403 截面，其中核对单到 " + PC_STR + "、短链总账到 " + INV_STR + "，另三份随本页同笔换值。"
)

NA_CH = (
    "Round 403 索引与站点两笔（索引 `ed3d4ad`、站点 `251d378`）："
    "`map.html` 接上第 397、398 两行（595 与 664 字节）到 168,281，表后那句的首句也从「表已排到第 397 行」修到「第 398 行」、链尾续 68 字节，`</table>` 随两行下移到第 576 行；"
    "`now.html` 四张卡换到 402–399，新两张 445 与 495、被挤掉的两张合计 961，整组 −21，台账句五处替换逐处等长、仍是 409 字节，整页 −21 到 21,754；"
    "`index.html` 的 `Latest` 段续 631 字节到 78,739，尾句与 href 一并推到 `round-402`；"
    "十六页合计 504,769 → 506,708，短链三列仍 267 / 232 / 171。"
)

rm = open(RM, encoding="utf-8").read()
na = open(NA, encoding="utf-8").read()
su = open(SU, encoding="utf-8").read()
check(len(rm.encode()) == RM_OLD, "rm_old %d" % len(rm.encode()))
check(len(na.encode()) == NA_OLD, "na_old %d" % len(na.encode()))
check(len(su.encode()) == SU_OLD, "su_old %d" % len(su.encode()))

for a, b, n in [
    ("（Round 401）", "（Round 403）", 1),
    ("| `index.html` | 78,108 | `3c4f348` |", "| `index.html` | 78,739 | `251d378` |", 1),
    ("| `map.html` | 166,952 | `3c4f348` |", "| `map.html` | 168,281 | `251d378` |", 1),
    ("| `now.html` | 21,775 | `3c4f348` |", "| `now.html` | 21,754 | `251d378` |", 1),
    ("| 194,536 字节 | 一轮一行，表体止于第 397 行 |", "| 195,548 字节 | 一轮一行，表体止于第 398 行 |", 1),
    ("206,573 字节，表行二百四十八条（含表头两行，数据 153–397", "208,451 字节，表行二百五十条（含表头两行，数据 153–399", 1),
    ("第六节 | 表体止于第 396 行 |", "第六节 | 表体止于第 398 行 |", 1),
    ("（145,743 字节）", "（" + PC_STR + " 字节）", 1),
    ("（81,062 字节）", "（" + INV_STR + " 字节）", 1),
]:
    check(rm.count(a) == n, "rm anchor %s x%d" % (a, rm.count(a)))
    rm = rm.replace(a, b)
check(rm.endswith("。\n\n"), "rm tail")
rm = rm[:-1] + RM_CH + "\n\n"
check(rm.count("Round 403") == 2, "rm 403 %d" % rm.count("Round 403"))
check(rm.count("`251d378`") == 4, "rm short %d" % rm.count("`251d378`"))

for a, b, n in [
    ("| `index.html` | 78,108 | 16 | — |", "| `index.html` | 78,739 | 16 | — |", 1),
    ("| `map.html` | 166,952 | 12 |", "| `map.html` | 168,281 | 12 |", 1),
    ("| `now.html` | 21,775 | 11 |", "| `now.html` | 21,754 | 11 |", 1),
    (
        "，R401 补第 395 行（记 R399）与第 396 行（记 R400）） |",
        "，R401 补第 395 行（记 R399）与第 396 行（记 R400），R403 补第 397 行（记 R401）与第 398 行（记 R402）） |",
        1,
    ),
    (
        "R401 复算 504,769（三页净涨 1,965：`map.html` 1,291、`now.html` 43、`index.html` 631）。",
        "R401 复算 504,769（三页净涨 1,965：`map.html` 1,291、`now.html` 43、`index.html` 631）。"
        "R403 复算 506,708（三页净涨 1,939：`map.html` 1,329、`now.html` −21、`index.html` 631）。",
        1,
    ),
]:
    check(na.count(a) == n, "na anchor %s x%d" % (a, na.count(a)))
    na = na.replace(a, b)
check(na.endswith("。\n\n"), "na tail")
na = na[:-1] + NA_CH + "\n\n"
check(na.count("Round 403") == 1, "na 403")

ROW = "| R403 | `251d378` | 78,739 | 168,281 | 21,754 | 506,708 | 506,708 | 0 |"
OLD_ROW = "| R401 | `3c4f348` | 78,108 | 166,952 | 21,775 | 504,769 | 504,769 | 0 |"
check(su.count(OLD_ROW) == 1, "su anchor %d" % su.count(OLD_ROW))
su = su.replace(OLD_ROW, OLD_ROW + "\n" + ROW)
check(su.count("R403") == 1, "su 403")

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
