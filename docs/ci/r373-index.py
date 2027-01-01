import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW368 = ("| 368 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r371-index.py`、"
          "`docs/ci/r371-site.py`、`.github/workflows/r371-index.yml`、`.github/workflows/r371-site.yml`、"
          "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-371.md` | "
          "这一轮将 R369、R370 欠下的索引与站点两笔补齐、末者建档：索引两页接上第 366、367 行，"
          "补记页 176,942 → 178,849、主索引 179,094 → 180,003、份数句到三百三十二份；"
          "站点三页到 151,000 / 21,525 / 68,789，`map.html` 补第 366 行、两段表后句推到 366 与 365，"
          "`now.html` 四卡换 370–367、台账句到 `round-369.md` / 三百三十四份 / 第 367 行，"
          "`index.html` 的 `Latest` 续 R369、R370 两段 | "
          "两支载荷 `777f575`、`e1f2f61` 各挂一支 runner `c7ac213`、`9552a4d`，"
          "索引数据 `388271d`、站点数据 `d2ca104`；建档 3,218（`d3da73a`）；十六页合计 478,209 → 479,248。 |")

ROW369 = ("| 369 | 主页 `docs/ci/r372-ledger-a.py`、`docs/ci/r372-ledger-b.py`、"
          "`.github/workflows/r372-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
          "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
          "`docs/rounds/round-372.md` | "
          "这一轮只将五份描述型台账从 R369 截面推到 R371，站点正文一个字节未动："
          "核对单 116,469 → 117,586、短链总账 70,980 → 71,631、阅读地图 113,336 → 114,080、"
          "导航审计 67,092 → 67,624、对账页 6,380 → 6,453 | "
          "两支载荷 `af9a63d` 加一支 runner `caca1f9`，五文件一笔落库 `73f5be9`；"
          "建档 3,057（`ad80f95`），`docs/rounds/` 到三百三十七份；十六页合计仍 479,248。 |")

N368 = ("| 368 | 2027-01-02 | [round-371.md](round-371.md) | "
        "补上 R369、R370 欠下的索引与站点两笔：索引两页 176,942 / 179,094 → 178,849 / 180,003、"
        "份数句到三百三十二份；站点三页 150,324 / 21,751 / 68,200 → 151,000 / 21,525 / 68,789，"
        "`map.html` 补第 366 行、`now.html` 四卡换 370–367、`index.html` 续 R369 与 R370 两段 | "
        "两支载荷加两支 runner，数据两笔落库（`388271d` / `d2ca104`）；建档 3,218（`d3da73a`）；"
        "十六页合计 478,209 → 479,248 |")

N369 = ("| 369 | 2027-01-02 | [round-372.md](round-372.md) | "
        "将五份描述型台账从 R369 截面推到 R371：核对单 116,469 → 117,586、短链总账 70,980 → 71,631、"
        "阅读地图 113,336 → 114,080、导航审计 67,092 → 67,624、对账页 6,380 → 6,453 | "
        "两支载荷加一支 runner，五文件一笔落库（`73f5be9`）；建档 3,057（`ad80f95`）；"
        "站点正文未动，十六页合计仍 479,248 |")

OLD_COUNT = "Round 36 到 Round 366，共三百三十二份，"
NEW_COUNT = "Round 36 到 Round 368，共三百三十四份，"


def tail():
    p = ROOT / "docs/rounds/index-tail.md"
    s = p.read_text(encoding="utf-8")
    assert "\n| 368 |" not in s, "line 368 already present"
    assert "\n| 367 | 主页 `docs/ci/r370-ledger-a.py`" in s, "row 367 anchor missing"
    L = s.split("\n")
    i = next(k for k, l in enumerate(L) if l.startswith("| 367 | 主页 `docs/ci/r370-ledger-a.py`"))
    assert L[i + 1] == "", "blank line after row 367 expected, got %r" % (L[i + 1][:40],)
    L[i + 1:i + 1] = [ROW368, ROW369]
    out = "\n".join(L)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def main_index():
    p = ROOT / "docs/rounds/README.md"
    s = p.read_text(encoding="utf-8")
    assert s.count(OLD_COUNT) == 1, "count sentence hits %d" % s.count(OLD_COUNT)
    assert s.count(NEW_COUNT) == 0
    s = s.replace(OLD_COUNT, NEW_COUNT)
    assert "\n| 369 | 2027-01-02" not in s, "line 369 already present"
    M = s.split("\n")
    j = next(k for k, l in enumerate(M) if l.startswith("| 367 | 2027-01-02 | [round-370.md]"))
    assert M[j + 1] == "", "blank line after row 367 expected, got %r" % (M[j + 1][:40],)
    assert M[j + 2].startswith('<p align'), "figure block expected after blank, got %r" % (M[j + 2][:40],)
    M[j + 1:j + 1] = [N368, N369]
    out = "\n".join(M)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


if __name__ == "__main__":
    print("index-tail.md ->", tail())
    print("README.md ->", main_index())
    if os.environ.get("DRY"):
        sys.exit(0)
