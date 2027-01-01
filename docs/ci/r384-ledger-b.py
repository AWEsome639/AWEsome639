import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs" / "reading-map.md"
NA = ROOT / "docs" / "site-nav-audit.md"
SU = ROOT / "docs" / "rounds" / "sums-audit.md"
PC = ROOT / "docs" / "publish-checks.md"
INV = ROOT / "docs" / "shortlink-inventory.md"

RM_PARA = (
    "Round 383 索引与站点各一笔（索引 `681bd37`、站点 `1c1ca8f`）：补记页 187,609 → 189,470、主索引 184,817 → 185,770，份数句到三百四十四份；"
    "站点三页到 155,130 / 21,640 / 72,486，三页 247,331 → 249,256、十六页 485,265 → 487,190。"
    "`map.html` 接上第 377、378 两行（641 与 620 字节），同轮将表后那句的首句从「表已排到第 376 行」修到「第 378 行」、链尾又续 68 字节；"
    "`now.html` 四卡 382–379、台账句 406 字节持平；`index.html` 的 `Latest` 续 R381 与 R382 两段 618 字节、尾句改指 `round-382`。"
)

NA_PARA = (
    "Round 383 索引与站点两笔（索引 `681bd37`、站点 `1c1ca8f`）：`map.html` 接上第 377、378 两行（641 与 620 字节）到 155,130，"
    "表后那句的首句也从「表已排到第 376 行」修到「第 378 行」、链尾续 68 字节，仍只剩一处；"
    "`now.html` 两张新卡（401 与 483）换掉第 377、378 两张（506 与 402），四卡 382–379、台账句等长仍在 406，到 21,640；"
    "`index.html` 的 `Latest` 续 R381 与 R382 两段 618 字节、尾句改指 `round-382`，到 72,486；三页 247,331 → 249,256，十六页 485,265 → 487,190。"
    "上面表里 `map.html` 那格的链尾也续上了第 377、378 两行，字节涨到 155,130。"
)

RM_REPL = [
    ("（Round 381）的", "（Round 383）的"),
    ("`index.html` | 71,868 | `4729689` |", "`index.html` | 72,486 | `1c1ca8f` |"),
    ("`map.html` | 153,799 | `4729689` |", "`map.html` | 155,130 | `1c1ca8f` |"),
    ("`now.html` | 21,664 | `4729689` |", "`now.html` | 21,640 | `1c1ca8f` |"),
    ("`docs/rounds/README.md` | 184,817 字节 | 一轮一行，表体止于第 377 行 |",
     "`docs/rounds/README.md` | 185,770 字节 | 一轮一行，表体止于第 379 行 |"),
    ("`docs/rounds/index-tail.md` | 187,609 字节，表行二百二十八条（含表头两行，数据 153–377，",
     "`docs/rounds/index-tail.md` | 189,470 字节，表行二百三十条（含表头两行，数据 153–379，"),
    ("`map.html` 第六节 | 表体止于第 376 行 |", "`map.html` 第六节 | 表体止于第 378 行 |"),
    ("`docs/publish-checks.md`（124,678 字节）", "`docs/publish-checks.md`（126,433 字节）"),
    ("`docs/shortlink-inventory.md`（75,009 字节）", "`docs/shortlink-inventory.md`（75,656 字节）"),
]

NA_REPL = [
    ("| `index.html` | 71,868 | 16 | — |", "| `index.html` | 72,486 | 16 | — |"),
    ("| `map.html` | 153,799 | 12 |", "| `map.html` | 155,130 | 12 |"),
    ("| `now.html` | 21,664 | 11 | — （首页写作 `./`） |", "| `now.html` | 21,640 | 11 | — （首页写作 `./`） |"),
    ("R381 补第 375 行（记 R379）与第 376 行（记 R380）） |",
     "R381 补第 375 行（记 R379）与第 376 行（记 R380），R383 补第 377 行（记 R381）与第 378 行（记 R382）） |"),
    ("R381 复算 485,265（三页净涨 1,978：`map.html` 1,305、`now.html` 54、`index.html` 619）。",
     "R381 复算 485,265（三页净涨 1,978：`map.html` 1,305、`now.html` 54、`index.html` 619）。"
     "R383 复算 487,190（三页净涨 1,925：`map.html` 1,331、`now.html` −24、`index.html` 618）。"),
]

SU_OLD = "| R381 | `4729689` | 71,868 | 153,799 | 21,664 | 485,265 | 485,265 | 0 |"
SU_NEW = SU_OLD + "\n| R383 | `1c1ca8f` | 72,486 | 155,130 | 21,640 | 487,190 | 487,190 | 0 |"

pc_bytes = len(PC.read_bytes())
inv_bytes = len(INV.read_bytes())
assert pc_bytes == 126433, pc_bytes
assert inv_bytes == 75656, inv_bytes

rm = RM.read_text()
na = NA.read_text()
su = SU.read_text()
rm_old = len(rm.encode())
na_old = len(na.encode())
su_old = len(su.encode())
assert rm_old == 117543, rm_old
assert na_old == 71209, na_old
assert su_old == 6818, su_old
assert rm.endswith("尾句改指 `round-380`。\n"), "rm tail"
assert na.endswith("字节涨到 153,799。\n"), "na tail"
assert not rm.endswith("\n\n")
assert not na.endswith("\n\n")
assert su.endswith("| 467,324 | 467,324 | 0 |\n"), "su tail"

for old, new in RM_REPL:
    assert rm.count(old) == 1, old
    rm = rm.replace(old, new)

for old, new in NA_REPL:
    assert na.count(old) == 1, old
    na = na.replace(old, new)

assert su.count(SU_OLD) == 1, "sums R381 row"
su = su.replace(SU_OLD, SU_NEW)

rm_new = rm.rstrip("\n") + "\n\n" + RM_PARA + "\n"
na_new = na.rstrip("\n") + "\n\n" + NA_PARA + "\n"

assert rm_new.endswith("尾句改指 `round-382`。\n")
assert rm_new.count("（Round 383）的") == 1
assert rm_new.count("1c1ca8f") == 4
assert na_new.endswith("字节涨到 155,130。\n")
assert na_new.count("155,130") == 3
assert na_new.count("72,486") == 2
assert na_new.count("21,640") == 2
assert "| R383 | `1c1ca8f` | 72,486 | 155,130 | 21,640 | 487,190 | 487,190 | 0 |" in su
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
