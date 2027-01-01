import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs" / "reading-map.md"
NA = ROOT / "docs" / "site-nav-audit.md"
SU = ROOT / "docs" / "rounds" / "sums-audit.md"
PC = ROOT / "docs" / "publish-checks.md"
INV = ROOT / "docs" / "shortlink-inventory.md"

RM_PARA = (
    "Round 387 索引与站点各一笔（索引 `c2e5a37`、站点 `c62cc14`）：补记页 191,301 → 193,132、主索引 186,724 → 187,678，份数句到三百四十八份；"
    "站点三页到 157,794 / 21,653 / 73,724，三页 251,207 → 253,171、十六页 489,141 → 491,105。"
    "`map.html` 接上第 381、382 两行（641 与 621 字节），同轮将表后那句的首句从「表已排到第 380 行」修到「第 382 行」、链尾又续 68 字节；"
    "`now.html` 四卡 386–383、台账句 406 字节持平、整页净 +13；`index.html` 的 `Latest` 续 R385 与 R386 两段 619 字节、尾句改指 `round-386`。"
)

NA_PARA = (
    "Round 387 索引与站点两笔（索引 `c2e5a37`、站点 `c62cc14`）：`map.html` 接上第 381、382 两行（641 与 621 字节）到 157,794，"
    "表后那句的首句也从「表已排到第 380 行」修到「第 382 行」、链尾续 68 字节，仍只剩一处；"
    "`now.html` 两张新卡（402 与 495）换掉第 382、381 两张（401 与 483），四卡 386–383、台账句等长仍在 406，整页净 +13 到 21,653；"
    "`index.html` 的 `Latest` 续 R385 与 R386 两段 619 字节、尾句改指 `round-386`，到 73,724；三页 251,207 → 253,171，十六页 489,141 → 491,105。"
    "上面表里 `map.html` 那格的链尾也续上了第 381、382 两行，字节涨到 157,794。"
)

RM_REPL = [
    ("（Round 385）的", "（Round 387）的"),
    ("`index.html` | 73,105 | `b3617e4` |", "`index.html` | 73,724 | `c62cc14` |"),
    ("`map.html` | 156,462 | `b3617e4` |", "`map.html` | 157,794 | `c62cc14` |"),
    ("`now.html` | 21,640 | `b3617e4` |", "`now.html` | 21,653 | `c62cc14` |"),
    ("`docs/rounds/README.md` | 186,724 字节 | 一轮一行，表体止于第 381 行 |",
     "`docs/rounds/README.md` | 187,678 字节 | 一轮一行，表体止于第 383 行 |"),
    ("`docs/rounds/index-tail.md` | 191,301 字节，表行二百三十二条（含表头两行，数据 153–381，",
     "`docs/rounds/index-tail.md` | 193,132 字节，表行二百三十四条（含表头两行，数据 153–383，"),
    ("站点仓 `map.html` 第六节 | 表体止于第 380 行 |", "站点仓 `map.html` 第六节 | 表体止于第 382 行 |"),
    ("`docs/publish-checks.md`（128,329 字节）", "`docs/publish-checks.md`（130,405 字节）"),
    ("`docs/shortlink-inventory.md`（76,306 字节）", "`docs/shortlink-inventory.md`（76,953 字节）"),
]

NA_REPL = [
    ("| `index.html` | 73,105 | 16 | — |", "| `index.html` | 73,724 | 16 | — |"),
    ("| `map.html` | 156,462 | 12 |", "| `map.html` | 157,794 | 12 |"),
    ("| `now.html` | 21,640 | 11 |", "| `now.html` | 21,653 | 11 |"),
    ("R385 补第 379 行（记 R383）与第 380 行（记 R384）） |",
     "R385 补第 379 行（记 R383）与第 380 行（记 R384），R387 补第 381 行（记 R385）与第 382 行（记 R386）） |"),
    ("R385 复算 489,141（三页净涨 1,951：`map.html` 1,332、`now.html` 0、`index.html` 619）。",
     "R385 复算 489,141（三页净涨 1,951：`map.html` 1,332、`now.html` 0、`index.html` 619）。"
     "R387 复算 491,105（三页净涨 1,964：`map.html` 1,332、`now.html` 13、`index.html` 619）。"),
]

SU_OLD = "| R385 | `b3617e4` | 73,105 | 156,462 | 21,640 | 489,141 | 489,141 | 0 |"
SU_NEW = SU_OLD + "\n| R387 | `c62cc14` | 73,724 | 157,794 | 21,653 | 491,105 | 491,105 | 0 |"

pc_bytes = len(PC.read_bytes())
inv_bytes = len(INV.read_bytes())
assert pc_bytes == 130405, pc_bytes
assert inv_bytes == 76953, inv_bytes

rm = RM.read_text()
na = NA.read_text()
su = SU.read_text()
rm_old = len(rm.encode())
na_old = len(na.encode())
su_old = len(su.encode())
assert rm_old == 118776, rm_old
assert na_old == 72915, na_old
assert su_old == 6964, su_old
assert rm.endswith("尾句改指 `round-384`。\n"), "rm tail"
assert na.endswith("字节涨到 156,462。\n"), "na tail"
assert not rm.endswith("\n\n")
assert not na.endswith("\n\n")
assert su.endswith("| 467,324 | 467,324 | 0 |\n"), "su tail"

for old, new in RM_REPL:
    assert rm.count(old) == 1, old
    rm = rm.replace(old, new)

for old, new in NA_REPL:
    assert na.count(old) == 1, old
    na = na.replace(old, new)

assert su.count(SU_OLD) == 1, "sums R385 row"
su = su.replace(SU_OLD, SU_NEW)

rm_new = rm.rstrip("\n") + "\n\n" + RM_PARA + "\n"
na_new = na.rstrip("\n") + "\n\n" + NA_PARA + "\n"

assert rm_new.endswith("尾句改指 `round-386`。\n")
assert rm_new.count("（Round 387）的") == 1
assert rm_new.count("c62cc14") == 4, rm_new.count("c62cc14")
assert rm_new.count("157,794") == 2, rm_new.count("157,794")
assert rm_new.count("（130,405 字节）") == 1
assert rm_new.count("（76,953 字节）") == 1
assert na_new.endswith("字节涨到 157,794。\n")
assert na_new.count("157,794") == 3, na_new.count("157,794")
assert na_new.count("73,724") == 2, na_new.count("73,724")
assert na_new.count("21,653") == 2, na_new.count("21,653")
assert "| R387 | `c62cc14` | 73,724 | 157,794 | 21,653 | 491,105 | 491,105 | 0 |" in su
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
