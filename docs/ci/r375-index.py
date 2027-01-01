import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW370 = ("| 370 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r373-index.py`、"
          "`docs/ci/r373-site.py`、`.github/workflows/r373-index.yml`、`.github/workflows/r373-site.yml`、"
          "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-373.md` | "
          "这一轮将 R371、R372 欠下的索引与站点两笔补齐、末者建档：索引两页接上第 368、369 行，"
          "补记页 178,849 → 180,527、主索引 180,003 → 180,930、份数句到三百三十四份；"
          "站点三页到 152,329 / 21,473 / 69,387，`map.html` 补第 367、368 行、两段表后句推到 368 与 367，"
          "`now.html` 四卡换 372–369、台账句到 `round-372.md` / 三百三十七份 / 第 369 行，"
          "`index.html` 的 `Latest` 续 R371、R372 两段 | "
          "两支载荷 `ccce68e`、`c2055bd` 各挂一支 runner `a6a6402`、`12ddf37`，"
          "索引数据 `3139bdd`、站点数据 `4871260`；建档 3,228（`b4be49e`）；十六页合计 479,248 → 481,123。 |")

ROW371 = ("| 371 | 主页 `docs/ci/r374-ledger-a.py`、`docs/ci/r374-ledger-b.py`、"
          "`.github/workflows/r374-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
          "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
          "`docs/rounds/round-374.md` | "
          "这一轮将五份描述型台账从 R371 截面一步推到 R373，站点正文一个字节未动："
          "核对单 117,586 → 118,841、短链总账 71,631 → 72,279、阅读地图 114,080 → 114,821、"
          "导航审计 67,624 → 68,167、对账页 6,453 → 6,526 | "
          "两支载荷 `bef89da`、`5c04d31` 加一支 runner `e9d391d`，五文件一笔落库 `cfe42a7`；"
          "建档 3,381（`821f699`），`docs/rounds/` 到三百三十九份；十六页合计仍 481,123。 |")

N370 = ("| 370 | 2027-01-02 | [round-373.md](round-373.md) | "
        "补上 R371、R372 欠下的索引与站点两笔：索引两页 178,849 / 180,003 → 180,527 / 180,930、"
        "份数句到三百三十四份；站点三页 151,000 / 21,525 / 68,789 → 152,329 / 21,473 / 69,387，"
        "`map.html` 补第 367、368 行、`now.html` 四卡换 372–369、`index.html` 续 R371 与 R372 两段 | "
        "两支载荷加两支 runner，数据两笔落库（`3139bdd` / `4871260`）；建档 3,228（`b4be49e`）；"
        "十六页合计 479,248 → 481,123 |")

N371 = ("| 371 | 2027-01-02 | [round-374.md](round-374.md) | "
        "将五份描述型台账从 R371 截面一步推到 R373：核对单 117,586 → 118,841、"
        "短链总账 71,631 → 72,279、阅读地图 114,080 → 114,821、导航审计 67,624 → 68,167、"
        "对账页 6,453 → 6,526 | "
        "两支载荷加一支 runner，五文件一笔落库（`cfe42a7`）；建档 3,381（`821f699`）；"
        "站点正文未动，十六页合计仍 481,123 |")

OLD_COUNT = "Round 36 到 Round 368，共三百三十四份，"
NEW_COUNT = "Round 36 到 Round 370，共三百三十六份，"


def tail():
    p = ROOT / "docs/rounds/index-tail.md"
    s = p.read_text(encoding="utf-8")
    assert "\n| 370 |" not in s, "line 370 already present"
    L = s.split("\n")
    i = next(k for k, l in enumerate(L) if l.startswith("| 369 | 主页 `docs/ci/r372-ledger-a.py`"))
    assert L[i + 1] == "", "blank line after row 369 expected, got %r" % (L[i + 1][:40],)
    L[i + 1:i + 1] = [ROW370, ROW371]
    out = "\n".join(L)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def main_index():
    p = ROOT / "docs/rounds/README.md"
    s = p.read_text(encoding="utf-8")
    assert s.count(OLD_COUNT) == 1, "count sentence hits %d" % s.count(OLD_COUNT)
    assert s.count(NEW_COUNT) == 0
    s = s.replace(OLD_COUNT, NEW_COUNT)
    assert "\n| 370 | 2027-01-02" not in s, "line 370 already present"
    M = s.split("\n")
    j = next(k for k, l in enumerate(M) if l.startswith("| 369 | 2027-01-02 | [round-372.md]"))
    assert M[j + 1] == "", "blank line after row 369 expected, got %r" % (M[j + 1][:40],)
    assert M[j + 2].startswith('<p align'), "figure block expected after blank, got %r" % (M[j + 2][:40],)
    M[j + 1:j + 1] = [N370, N371]
    out = "\n".join(M)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


if __name__ == "__main__":
    print("index-tail.md ->", tail())
    print("README.md ->", main_index())
    if os.environ.get("DRY"):
        sys.exit(0)
