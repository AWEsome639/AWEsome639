import os
import sys

HOME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RM = os.path.join(HOME, "docs", "reading-map.md")
NA = os.path.join(HOME, "docs", "site-nav-audit.md")
SU = os.path.join(HOME, "docs", "rounds", "sums-audit.md")
PC = os.path.join(HOME, "docs", "publish-checks.md")
INV = os.path.join(HOME, "docs", "shortlink-inventory.md")

RM_OLD = 124364
NA_OLD = 81589
SU_OLD = 7694
RM_NEW_EXPECT = 124919
NA_NEW_EXPECT = 82415
SU_NEW_EXPECT = 7767


def check(cond, msg):
    if not cond:
        print("FAIL " + msg)
        sys.exit(1)


pc_n = len(open(PC, encoding="utf-8").read().encode())
inv_n = len(open(INV, encoding="utf-8").read().encode())
check(pc_n > 149734 and inv_n > 82335, "A must run before B: %d %d" % (pc_n, inv_n))
PC_STR = "{:,}".format(pc_n)
INV_STR = "{:,}".format(inv_n)

RM_CH = (
    "Round 407 索引与站点各一笔（索引 `a376353`、站点 `af87d57`）："
    "补记页 210,318 → 212,183、主索引 196,549 → 197,551，表体止于第 403 行、表行二百五十四条，份数句到三百六十八份；"
    "站点三页到 170,918 / 21,733 / 79,980（`now.html` 净减 10 字节，全在四卡，台账句五处等长仍是 409 字节），十六页 510,565（第一次过 510,000）；"
    "这一笔同时将五份描述型台账推到 R407 截面，其中核对单到 " + PC_STR + "、短链总账到 " + INV_STR + "，另三份随本页同笔换值。"
)

NA_CH = (
    "Round 407 索引与站点两笔（索引 `a376353`、站点 `af87d57`）："
    "`map.html` 接上第 401、402 两行（595 与 654 字节）到 170,918，表后那句的首句也从「表已排到第 400 行」修到「第 402 行」、链尾续 68 字节，`</table>` 随两行下移到第 580 行；"
    "`now.html` 四张卡换到 406–403，新两张 435 与 495、被挤掉的两张合计 940，整组 −10，台账句五处替换逐处等长、仍是 409 字节，整页 −10 到 21,733；"
    "`index.html` 的 `Latest` 段续 621 字节到 79,980，尾句与 href 一并推到 `round-406`；"
    "十六页合计 508,635 → 510,565，短链三列仍 267 / 232 / 171。"
)

rm = open(RM, encoding="utf-8").read()
na = open(NA, encoding="utf-8").read()
su = open(SU, encoding="utf-8").read()
check(len(rm.encode()) == RM_OLD, "rm_old %d" % len(rm.encode()))
check(len(na.encode()) == NA_OLD, "na_old %d" % len(na.encode()))
check(len(su.encode()) == SU_OLD, "su_old %d" % len(su.encode()))

for a, b, n in [
    ("（Round 405）", "（Round 407）", 1),
    ("| `index.html` | 79,359 | `2e7f673` |", "| `index.html` | 79,980 | `af87d57` |", 1),
    ("| `map.html` | 169,599 | `2e7f673` |", "| `map.html` | 170,918 | `af87d57` |", 1),
    ("| `now.html` | 21,743 | `2e7f673` |", "| `now.html` | 21,733 | `af87d57` |", 1),
    ("| 196,549 字节 | 一轮一行，表体止于第 400 行 |", "| 197,551 字节 | 一轮一行，表体止于第 402 行 |", 1),
    ("210,318 字节，表行二百五十二条（含表头两行，数据 153–401", "212,183 字节，表行二百五十四条（含表头两行，数据 153–403", 1),
    ("第六节 | 表体止于第 400 行 |", "第六节 | 表体止于第 402 行 |", 1),
    ("（149,734 字节）", "（" + PC_STR + " 字节）", 1),
    ("（82,335 字节）", "（" + INV_STR + " 字节）", 1),
]:
    check(rm.count(a) == n, "rm anchor %s x%d" % (a, rm.count(a)))
    rm = rm.replace(a, b)
check(rm.endswith("。\n\n"), "rm tail")
rm = rm[:-1] + RM_CH + "\n\n"
check(rm.count("Round 407") == 2, "rm 407 %d" % rm.count("Round 407"))
print("rm af87d57", rm.count("`af87d57`"), "2e7f673", rm.count("`2e7f673`"), "251d378", rm.count("`251d378`"))

for a, b, n in [
    ("| `index.html` | 79,359 | 16 | — |", "| `index.html` | 79,980 | 16 | — |", 1),
    ("| `map.html` | 169,599 | 12 |", "| `map.html` | 170,918 | 12 |", 1),
    ("| `now.html` | 21,743 | 11 |", "| `now.html` | 21,733 | 11 |", 1),
    (
        "，R405 补第 399 行（记 R403）与第 400 行（记 R404）） |",
        "，R405 补第 399 行（记 R403）与第 400 行（记 R404），R407 补第 401 行（记 R405）与第 402 行（记 R406）） |",
        1,
    ),
    (
        "R405 复算 508,635（三页净涨 1,927：`map.html` 1,318、`now.html` −11、`index.html` 620）。",
        "R405 复算 508,635（三页净涨 1,927：`map.html` 1,318、`now.html` −11、`index.html` 620）。"
        "R407 复算 510,565（三页净涨 1,930：`map.html` 1,319、`now.html` −10、`index.html` 621）。",
        1,
    ),
]:
    check(na.count(a) == n, "na anchor %s x%d" % (a, na.count(a)))
    na = na.replace(a, b)
check(na.endswith("。\n\n"), "na tail")
na = na[:-1] + NA_CH + "\n\n"
check(na.count("Round 407") == 1, "na 407 %d" % na.count("Round 407"))

ROW = "| R407 | `af87d57` | 79,980 | 170,918 | 21,733 | 510,565 | 510,565 | 0 |"
OLD_ROW = "| R405 | `2e7f673` | 79,359 | 169,599 | 21,743 | 508,635 | 508,635 | 0 |"
check(su.count(OLD_ROW) == 1, "su anchor %d" % su.count(OLD_ROW))
su = su.replace(OLD_ROW, OLD_ROW + "\n" + ROW)
check(su.count("R407") == 1, "su 407")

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
