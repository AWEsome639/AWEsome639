import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / "docs/rounds/index-tail.md"
MAIN = ROOT / "docs/rounds/README.md"

R382 = (
    "| 382 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r385-index.py`、"
    "`docs/ci/r385-site.py`、`.github/workflows/r385-index.yml`、`.github/workflows/r385-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-385.md` | "
    "这一轮将 R383、R384 两轮欠下的索引与站点补齐、末者建档：索引两页接上第 380、381 行，"
    "补记页 189,470 → 191,301、主索引 185,770 → 186,724、份数句到三百四十六份；"
    "站点三页到 73,105 / 156,462 / 21,640，`map.html` 补第 379、380 行、"
    "表后句首句数字与链尾一并推到第 380 行，`now.html` 四卡换 384–381、"
    "台账句到 `round-384.md` / 三百四十八份 / 第 381 行，`index.html` 的 `Latest` 续 R383、R384 两段 | "
    "两支载荷 `d353582`、`81f7b53` 各挂一支 runner `47d0a10`、`4102b35`，索引数据 `fbc92ae`、"
    "站点数据 `b3617e4`；建档 2,802（`143fcb3`）；十六页合计 487,190 → 489,141。 |"
)
R383 = (
    "| 383 | 主页 `docs/ci/r386-ledger-a.py`、`docs/ci/r386-ledger-b.py`、"
    "`.github/workflows/r386-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-386.md` | "
    "这一轮将五份描述型台账从 R383 截面一步推到 R385，站点正文一个字节未动："
    "核对单 126,433 → 128,329、短链总账 75,656 → 76,306、阅读地图 118,149 → 118,776、"
    "导航审计 72,058 → 72,915、对账页 6,891 → 6,964，另将阅读地图时点句、"
    "页表三行短号 `b3617e4`、五层表两行与落点行一并推到现量 | "
    "两支载荷 `60214aa` 一笔两文件加一支 runner `ac9b3a0`，五文件一笔落库 `06c4e7f`；"
    "建档 2,928（`160e99c`），`docs/rounds/` 到三百五十一份；十六页合计仍 489,141。 |"
)
M382 = (
    "| 382 | 2027-01-02 | [round-385.md](round-385.md) | "
    "将 R383、R384 欠下的索引与站点两笔补齐：索引两页 189,470 / 185,770 → 191,301 / 186,724、"
    "份数句到三百四十六份；站点三页 155,130 / 21,640 / 72,486 → 73,105 / 156,462 / 21,640，"
    "`map.html` 补第 379、380 行并续链尾、`now.html` 四卡换 384–381、`index.html` 续 R383 与 R384 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`fbc92ae` / `b3617e4`）；建档 2,802（`143fcb3`）；"
    "十六页合计 487,190 → 489,141 |"
)
M383 = (
    "| 383 | 2027-01-02 | [round-386.md](round-386.md) | "
    "将五份描述型台账从 R383 截面一步推到 R385：核对单 126,433 → 128,329、"
    "短链总账 75,656 → 76,306、阅读地图 118,149 → 118,776、导航审计 72,058 → 72,915、"
    "对账页 6,891 → 6,964 | 两支载荷加一支 runner，五文件一笔落库（`06c4e7f`）；"
    "建档 2,928（`160e99c`）；站点正文未动，十六页合计仍 489,141 |"
)
COUNT_OLD = "Round 36 到 Round 380，共三百四十六份"
COUNT_NEW = "Round 36 到 Round 382，共三百四十八份"

a_raw = TAIL.read_text()
b_raw = MAIN.read_text()
a_old, b_old = len(a_raw.encode()), len(b_raw.encode())
assert a_old == 191301, a_old
assert b_old == 186724, b_old
A = a_raw.split("\n")
B = b_raw.split("\n")
assert A[240].startswith("| 381 |"), A[240][:20]
assert A[241] == "", repr(A[241])
assert B[367].startswith("| 381 |"), B[367][:20]
assert B[368] == "", repr(B[368])
assert B[18].count(COUNT_OLD) == 1, "count sentence"

A[241:241] = [R382, R383]
B[368:368] = [M382, M383]
B[18] = B[18].replace(COUNT_OLD, COUNT_NEW)
assert B[18].count("三百四十八份") == 1

a_new = "\n".join(A)
b_new = "\n".join(B)
assert a_new.startswith(a_raw[:200])
assert a_new.count("| 383 |") == 1, a_new.count("| 383 |")
assert b_new.count("round-386.md") >= 1

if os.environ.get("DRY") == "1":
    print("DRY index-tail", a_old, "->", len(a_new.encode()), len(a_new.encode()) - a_old)
    print("DRY main", b_old, "->", len(b_new.encode()), len(b_new.encode()) - b_old)
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_new)
print("index-tail", a_old, "->", len(a_new.encode()), len(a_new.encode()) - a_old)
print("main", b_old, "->", len(b_new.encode()), len(b_new.encode()) - b_old)
print("written")
