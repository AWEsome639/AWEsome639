import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs" / "reading-map.md"
NA = ROOT / "docs" / "site-nav-audit.md"
SU = ROOT / "docs" / "rounds" / "sums-audit.md"
PC = ROOT / "docs" / "publish-checks.md"
INV = ROOT / "docs" / "shortlink-inventory.md"

RM_PARA = (
    "Round 385 索引与站点各一笔（索引 `fbc92ae`、站点 `b3617e4`）：补记页 189,470 → 191,301、主索引 185,770 → 186,724，份数句到三百四十六份；"
    "站点三页到 156,462 / 21,640 / 73,105，三页 249,256 → 251,207、十六页 487,190 → 489,141。"
    "`map.html` 接上第 379、380 两行（641 与 621 字节），同轮将表后那句的首句从「表已排到第 378 行」修到「第 380 行」、链尾又续 68 字节；"
    "`now.html` 四卡 384–381、台账句 406 字节持平、整页净零；`index.html` 的 `Latest` 续 R383 与 R384 两段 619 字节、尾句改指 `round-384`。"
)

NA_PARA = (
    "Round 385 索引与站点两笔（索引 `fbc92ae`、站点 `b3617e4`）：`map.html` 接上第 379、380 两行（641 与 621 字节）到 156,462，"
    "表后那句的首句也从「表已排到第 378 行」修到「第 380 行」、链尾续 68 字节，仍只剩一处；"
    "`now.html` 两张新卡（402 与 483）换掉第 382、381 两张（401 与 483），四卡 384–381、台账句等长仍在 406，整页净零仍 21,640；"
    "`index.html` 的 `Latest` 续 R383 与 R384 两段 619 字节、尾句改指 `round-384`，到 73,105；三页 249,256 → 251,207，十六页 487,190 → 489,141。"
    "上面表里 `map.html` 那格的链尾也续上了第 379、380 两行，字节涨到 156,462。"
)

RM_REPL = [
    ("（Round 383）的", "（Round 385）的"),
    ("`index.html` | 72,486 | `1c1ca8f` |", "`index.html` | 73,105 | `b3617e4` |"),
    ("`map.html` | 155,130 | `1c1ca8f` |", "`map.html` | 156,462 | `b3617e4` |"),
    ("`now.html` | 21,640 | `1c1ca8f` |", "`now.html` | 21,640 | `b3617e4` |"),
    ("`docs/rounds/README.md` | 185,770 字节 | 一轮一行，表体止于第 379 行 |",
     "`docs/rounds/README.md` | 186,724 字节 | 一轮一行，表体止于第 381 行 |"),
    ("`docs/rounds/index-tail.md` | 189,470 字节，表行二百三十条（含表头两行，数据 153–379，",
     "`docs/rounds/index-tail.md` | 191,301 字节，表行二百三十二条（含表头两行，数据 153–381，"),
    ("站点仓 `map.html` 第六节 | 表体止于第 378 行 |", "站点仓 `map.html` 第六节 | 表体止于第 380 行 |"),
    ("`docs/publish-checks.md`（126,433 字节）", "`docs/publish-checks.md`（128,329 字节）"),
    ("`docs/shortlink-inventory.md`（75,656 字节）", "`docs/shortlink-inventory.md`（76,306 字节）"),
]

NA_REPL = [
    ("| `index.html` | 72,486 | 16 | — |", "| `index.html` | 73,105 | 16 | — |"),
    ("| `map.html` | 155,130 | 12 |", "| `map.html` | 156,462 | 12 |"),
    ("R383 补第 377 行（记 R381）与第 378 行（记 R382）） |",
     "R383 补第 377 行（记 R381）与第 378 行（记 R382），R385 补第 379 行（记 R383）与第 380 行（记 R384）） |"),
    ("R383 复算 487,190（三页净涨 1,925：`map.html` 1,331、`now.html` −24、`index.html` 618）。",
     "R383 复算 487,190（三页净涨 1,925：`map.html` 1,331、`now.html` −24、`index.html` 618）。"
     "R385 复算 489,141（三页净涨 1,951：`map.html` 1,332、`now.html` 0、`index.html` 619）。"),
]

SU_OLD = "| R383 | `1c1ca8f` | 72,486 | 155,130 | 21,640 | 487,190 | 487,190 | 0 |"
SU_NEW = SU_OLD + "\n| R385 | `b3617e4` | 73,105 | 156,462 | 21,640 | 489,141 | 489,141 | 0 |"

pc_bytes = len(PC.read_bytes())
inv_bytes = len(INV.read_bytes())
assert pc_bytes == 128329, pc_bytes
assert inv_bytes == 76306, inv_bytes

rm = RM.read_text()
na = NA.read_text()
su = SU.read_text()
rm_old = len(rm.encode())
na_old = len(na.encode())
su_old = len(su.encode())
assert rm_old == 118149, rm_old
assert na_old == 72058, na_old
assert su_old == 6891, su_old
assert rm.endswith("尾句改指 `round-382`。\n"), "rm tail"
assert na.endswith("字节涨到 155,130。\n"), "na tail"
assert not rm.endswith("\n\n")
assert not na.endswith("\n\n")
assert su.endswith("| 467,324 | 467,324 | 0 |\n"), "su tail"

for old, new in RM_REPL:
    assert rm.count(old) == 1, old
    rm = rm.replace(old, new)

for old, new in NA_REPL:
    assert na.count(old) == 1, old
    na = na.replace(old, new)

assert su.count(SU_OLD) == 1, "sums R383 row"
su = su.replace(SU_OLD, SU_NEW)

rm_new = rm.rstrip("\n") + "\n\n" + RM_PARA + "\n"
na_new = na.rstrip("\n") + "\n\n" + NA_PARA + "\n"

assert rm_new.endswith("尾句改指 `round-384`。\n")
assert rm_new.count("（Round 385）的") == 1
assert rm_new.count("b3617e4") == 4
assert rm_new.count("156,462") == 2
assert na_new.endswith("字节涨到 156,462。\n")
assert na_new.count("156,462") == 3, na_new.count("156,462")
assert na_new.count("73,105") == 2, na_new.count("73,105")
assert na_new.count("21,640") == 3, na_new.count("21,640")
assert "| R385 | `b3617e4` | 73,105 | 156,462 | 21,640 | 489,141 | 489,141 | 0 |" in su
assert su.count("| R358 | `b4ebd37` | 64,365 | 143,163 | 21,862 | 467,324 | 467,324 | 0 |") == 2
assert not rm_new.endswith("\n\n")
assert not na_new.endswith("\n\n")

rm_bytes = len(rm_new.encode())
na_bytes = len(na_new.encode())
su_bytes = len(su.encode())
print("reading-map", rm_old, "->", rm_bytes, rm_bytes - rm_old)
print("site-nav-audit", na_old, "->", na_bytes, na_bytes - na_old)
print("sums-audit", su_old, "->", su_bytes, su_bytes - su_old)

if os.environ.get("DRY") != "1":
    RM.write_text(rm_new)
    NA.write_text(na_new)
    SU.write_text(su)
    print("written")
