import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW372 = ("| 372 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r375-index.py`、"
          "`docs/ci/r375-site.py`、`.github/workflows/r375-index.yml`、`.github/workflows/r375-site.yml`、"
          "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-375.md` | "
          "这一轮将 R373、R374 欠下的索引与站点两笔补齐、末者建档：索引两页接上第 370、371 行，"
          "补记页 180,527 → 182,226、主索引 180,930 → 181,869、份数句到三百三十六份；"
          "站点三页到 153,664 / 21,530 / 69,997，`map.html` 补第 369、370 行、两段表后句推到 370 与 369，"
          "`now.html` 四卡换 374–371、台账句到 `round-374.md` / 三百三十九份 / 第 371 行，"
          "`index.html` 的 `Latest` 续 R373、R374 两段 | "
          "两支载荷 `819f32d`、`cce9d31` 各挂一支 runner `4f29b44`、`69db910`，"
          "索引数据 `c5d30b0`、站点数据 `90b7df6`；建档 3,373（`995cdb7`）；十六页合计 481,123 → 483,125。 |")

ROW373 = ("| 373 | 主页 `docs/ci/r376-ledger-a.py`、`docs/ci/r376-ledger-b.py`、"
          "`.github/workflows/r376-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
          "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
          "`docs/rounds/round-376.md` | "
          "这一轮将五份描述型台账从 R371 截面一步推到 R375，站点正文一个字节未动："
          "核对单 118,841 → 120,108、短链总账 72,279 → 72,967、阅读地图 114,821 → 115,574、"
          "导航审计 68,167 → 68,722、对账页 6,526 → 6,599 | "
          "两支载荷 `6e7bcdc`、`05c93a9` 加一支 runner `8d25020`，五文件一笔落库 `923237e`；"
          "建档 3,312（`f993a15`），`docs/rounds/` 到三百四十份；十六页合计仍 483,125。 |")

N372 = ("| 372 | 2027-01-02 | [round-375.md](round-375.md) | "
        "补上 R373、R374 欠下的索引与站点两笔：索引两页 180,527 / 180,930 → 182,226 / 181,869、"
        "份数句到三百三十六份；站点三页 152,329 / 21,473 / 69,387 → 153,664 / 21,530 / 69,997，"
        "`map.html` 补第 369、370 行、`now.html` 四卡换 374–371、`index.html` 续 R373 与 R374 两段 | "
        "两支载荷加两支 runner，数据两笔落库（`c5d30b0` / `90b7df6`）；建档 3,373（`995cdb7`）；"
        "十六页合计 481,123 → 483,125 |")

N373 = ("| 373 | 2027-01-02 | [round-376.md](round-376.md) | "
        "将五份描述型台账从 R371 截面一步推到 R375：核对单 118,841 → 120,108、"
        "短链总账 72,279 → 72,967、阅读地图 114,821 → 115,574、导航审计 68,167 → 68,722、"
        "对账页 6,526 → 6,599 | "
        "两支载荷加一支 runner，五文件一笔落库（`923237e`）；建档 3,312（`f993a15`）；"
        "站点正文未动，十六页合计仍 483,125 |")

OLD_COUNT = "Round 36 到 Round 370，共三百三十六份，"
NEW_COUNT = "Round 36 到 Round 372，共三百三十八份，"


def tail():
    p = ROOT / "docs/rounds/index-tail.md"
    s = p.read_text(encoding="utf-8")
    assert "\n| 372 |" not in s, "line 372 already present"
    L = s.split("\n")
    i = next(k for k, l in enumerate(L) if l.startswith("| 371 | 主页 `docs/ci/r374-ledger-a.py`"))
    assert L[i + 1] == "", "blank line after row 371 expected, got %r" % (L[i + 1][:40],)
    L[i + 1:i + 1] = [ROW372, ROW373]
    out = "\n".join(L)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


def main_index():
    p = ROOT / "docs/rounds/README.md"
    s = p.read_text(encoding="utf-8")
    assert s.count(OLD_COUNT) == 1, "count sentence hits %d" % s.count(OLD_COUNT)
    assert s.count(NEW_COUNT) == 0
    s = s.replace(OLD_COUNT, NEW_COUNT)
    assert "\n| 372 | 2027-01-02" not in s, "line 372 already present"
    M = s.split("\n")
    j = next(k for k, l in enumerate(M) if l.startswith("| 371 | 2027-01-02 | [round-374.md]"))
    assert M[j + 1] == "", "blank line after row 371 expected, got %r" % (M[j + 1][:40],)
    assert M[j + 2].startswith('<p align'), "figure block expected after blank, got %r" % (M[j + 2][:40],)
    M[j + 1:j + 1] = [N372, N373]
    out = "\n".join(M)
    p.write_text(out, encoding="utf-8")
    return len(out.encode("utf-8"))


if __name__ == "__main__":
    print("index-tail.md ->", tail())
    print("README.md ->", main_index())
    if os.environ.get("DRY"):
        sys.exit(0)
