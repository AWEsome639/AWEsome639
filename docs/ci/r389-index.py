import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / "docs/rounds/index-tail.md"
MAIN = ROOT / "docs/rounds/README.md"

R384 = (
    "| 384 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r387-index.py`、"
    "`docs/ci/r387-site.py`、`.github/workflows/r387-index.yml`、`.github/workflows/r387-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-387.md` | "
    "这一轮将 R385、R386 两轮欠下的索引与站点补齐、末者建档：索引两页接上第 382、383 行，"
    "补记页 191,301 → 193,132、主索引 186,724 → 187,678、份数句到三百五十份；"
    "站点三页到 73,724 / 157,794 / 21,653，`map.html` 补第 381、382 行、"
    "表后句首句数字与链尾一并推到第 382 行，`now.html` 四卡换 386–383、"
    "台账句到 `round-386.md` / 三百五十份 / 第 383 行，`index.html` 的 `Latest` 续 R385、R386 两段 | "
    "两支载荷 `6c601d4`、`71d84ce` 各挂一支 runner，索引数据 `c2e5a37`、"
    "站点数据 `c62cc14`；建档 3,169（`ff05150`）；十六页合计 489,141 → 491,105。 |"
)
R385 = (
    "| 385 | 主页 `docs/ci/r388-ledger-a.py`、`docs/ci/r388-ledger-b.py`、"
    "`.github/workflows/r388-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-388.md` | "
    "这一轮将五份描述型台账从 R385 截面一步推到 R387，站点正文一个字节未动："
    "核对单 128,329 → 130,405（新起 `### Round 387` 章）、短链总账 76,306 → 76,953、"
    "阅读地图 118,776 → 119,401、导航审计 72,915 → 73,775、对账页 6,964 → 7,037，"
    "另将阅读地图时点句、页表三行短号 `c62cc14`、五层表与落点行一并推到现量 | "
    "两支载荷 `f24e2df` 一笔两文件加一支 runner `d13da8a`，五文件一笔落库 `93fd318`；"
    "建档 3,764（`54877f4`），`docs/rounds/` 到三百五十三份；十六页合计仍 491,105。 |"
)
M384 = (
    "| 384 | 2027-01-02 | [round-387.md](round-387.md) | "
    "将 R385、R386 欠下的索引与站点两笔补齐：索引两页 191,301 / 186,724 → 193,132 / 187,678、"
    "份数句到三百五十份；站点三页 156,462 / 21,640 / 73,105 → 73,724 / 157,794 / 21,653，"
    "`map.html` 补第 381、382 行并续链尾、`now.html` 四卡换 386–383、`index.html` 续 R385 与 R386 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`c2e5a37` / `c62cc14`）；建档 3,169（`ff05150`）；"
    "十六页合计 489,141 → 491,105 |"
)
M385 = (
    "| 385 | 2027-01-02 | [round-388.md](round-388.md) | "
    "将五份描述型台账从 R385 截面一步推到 R387：核对单 128,329 → 130,405、"
    "短链总账 76,306 → 76,953、阅读地图 118,776 → 119,401、导航审计 72,915 → 73,775、"
    "对账页 6,964 → 7,037 | 两支载荷加一支 runner，五文件一笔落库（`93fd318`）；"
    "建档 3,764（`54877f4`）；站点正文未动，十六页合计仍 491,105 |"
)
COUNT_OLD = "Round 36 到 Round 382，共三百四十八份"
COUNT_NEW = "Round 36 到 Round 384，共三百五十份"

a_raw = TAIL.read_text()
b_raw = MAIN.read_text()
a_old, b_old = len(a_raw.encode()), len(b_raw.encode())
assert a_old == 193132, a_old
assert b_old == 187678, b_old
A = a_raw.split("\n")
B = b_raw.split("\n")
assert A[242].startswith("| 383 |"), A[242][:20]
assert A[243] == "", repr(A[243])
assert B[369].startswith("| 383 |"), B[369][:20]
assert B[370] == "", repr(B[370])
assert B[18].count(COUNT_OLD) == 1, "count sentence"
assert a_raw.count(R384) == 0 and b_raw.count(M385) == 0

b18_old = B[18]
A[243:243] = [R384, R385]
B[370:370] = [M384, M385]
B[18] = B[18].replace(COUNT_OLD, COUNT_NEW)
assert B[18].count("三百五十份") == 1
assert len(B[18].encode()) == len(b18_old.encode()) - 3, "份数句少一个汉字"

a_new = "\n".join(A)
b_new = "\n".join(B)
assert a_new.startswith(a_raw[:200])
assert a_new.count("| 384 |") == 1, a_new.count("| 384 |")
assert a_new.count("| 385 |") == 1, a_new.count("| 385 |")
assert b_new.count("round-388.md") >= 2

if os.environ.get("DRY") == "1":
    print("DRY index-tail", a_old, "->", len(a_new.encode()), len(a_new.encode()) - a_old)
    print("DRY main", b_old, "->", len(b_new.encode()), len(b_new.encode()) - b_old)
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_new)
print("index-tail", a_old, "->", len(a_new.encode()), len(a_new.encode()) - a_old)
print("main", b_old, "->", len(b_new.encode()), len(b_new.encode()) - b_old)
print("written")
