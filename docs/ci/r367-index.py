#!/usr/bin/env python3
"""Round 367: 索引两页接上第 363 行（补记页 + 主索引 + 份数句）。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / "docs/rounds/index-tail.md"
MAIN = ROOT / "docs/rounds/README.md"

ROW_TAIL = (
    "| 363 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r366-index.py`、"
    "`docs/ci/r366-ledger-a.py`、`docs/ci/r366-ledger-b.py`、`.github/workflows/r366-index.yml`、"
    "`.github/workflows/r366-site.yml`、`.github/workflows/r366-ledgers.yml`、`docs/publish-checks.md`、"
    "`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、"
    "`docs/rounds/sums-audit.md`、`docs/rounds/round-366.md` | 这一轮补 R365 欠下的索引与站点两笔，"
    "再把五份台账一次推到本轮现量：索引两页接上第 362 行（补记页 172,263 → 173,520、"
    "主索引 177,128 → 177,624、份数句到「Round 36 到 Round 361，共三百二十七份」）；"
    "站点三页一笔到 148,259 / 21,884 / 67,173，`map.html` 补第 362 行、两段表后句一起推到 362 与 361，"
    "`now.html` 四卡换 365–360、台账句到 `round-365.md` / 三百三十份 / 二百一十条 / 173,520 字节 / 第 362 行，"
    "`index.html` 的 `Latest` 续 R364 与 R365 两段；五份描述型台账收口到 114,154 / 69,736 / 112,134 / "
    "66,085 / 6,234，十六页合计 473,966 → 475,250；建档 3,475（`691139b`）。三处坑："
    "载荷里「添」字走形，与「把 / 将」同为等字节改动、`len` 全等，只有 `cmp` 抓得到；"
    "`473,966` 在短链总账里住三枚，`grep -c` 数行不数次数；DRY 会写文件，重跑前须 `git checkout --` 复位。 |"
)

ROW_MAIN = (
    "| 363 | 2027-01-02 | [round-366.md](round-366.md) | 补 R365 欠下的索引与站点两笔："
    "索引两页 172,263 / 177,128 → 173,520 / 177,624、份数句到三百二十七份；"
    "站点三页 147,429 / 21,967 / 66,636 → 148,259 / 21,884 / 67,173，"
    "`map.html` 补第 362 行、`now.html` 四卡换 365–360、`index.html` 续 R364 与 R365 两段 | "
    "五份台账一次推到本轮现量 114,154 / 69,736 / 112,134 / 66,085 / 6,234，"
    "十六页合计 473,966 → 475,250 | "
    "`ab002f2` `7689502` `69b0f7a` `323fb9d` `c0aa92d` `88c0eaa` `62cdcd4` `e1e39ac` `ef9fa27` "
    "`f34358d` `dd23786` `691139b` |"
)

OLD_COUNT = "Round 36 到 Round 361，共三百二十七份"
NEW_COUNT = "Round 36 到 Round 362，共三百二十八份"

old_tail_n = TAIL.stat().st_size
old_main_n = MAIN.stat().st_size

A = TAIL.read_text(encoding="utf-8").split("\n")
assert A[221].startswith("| 362 | "), A[221][:30]
assert A[222] == "", repr(A[222][:30])
A[222:222] = [ROW_TAIL]
new_tail = "\n".join(A)

B = MAIN.read_text(encoding="utf-8").split("\n")
assert B[348].startswith("| 362 | 2027-01-02 | [round-365.md]"), B[348][:60]
assert B[349] == "", repr(B[349][:30])
B[349:349] = [ROW_MAIN]
new_main = "\n".join(B)
assert new_main.count(OLD_COUNT) == 1, new_main.count(OLD_COUNT)
assert new_main.count(NEW_COUNT) == 0
new_main = new_main.replace(OLD_COUNT, NEW_COUNT)
assert new_main.count(NEW_COUNT) == 1
assert new_main.count(OLD_COUNT) == 0

TAIL.write_text(new_tail, encoding="utf-8")
MAIN.write_text(new_main, encoding="utf-8")

print("index-tail  %d -> %d" % (old_tail_n, TAIL.stat().st_size))
print("README      %d -> %d" % (old_main_n, MAIN.stat().st_size))
print("row tail %d / row main %d" % (len(ROW_TAIL.encode()), len(ROW_MAIN.encode())))

if os.environ.get("DRY"):
    sys.exit(0)
