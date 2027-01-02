#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R425 索引笔：补记页与主索引各接第 420、421 两行，份数句推到三百八十六份。

只加不删。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / "docs/rounds/index-tail.md"
MAIN = ROOT / "docs/rounds/README.md"

EXPECT_TAIL = 227061
EXPECT_MAIN = 206215

ROW420 = (
    "| 420 | 站点 `map.html`、`now.html`、`index.html`、`ci/r423-site.py`、"
    "`.github/workflows/r423-site.yml`；主页 `docs/ci/r423-index.py`、"
    "`.github/workflows/r423-index.yml`、`docs/rounds/index-tail.md`、"
    "`docs/rounds/README.md`、`docs/rounds/round-423.md` | "
    "这一轮将 R421、R422 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 225,382 / 205,093 → "
    "227,061 / 206,215、份数句到三百八十四份；站点三页 181,061 / 21,897 / 84,963 → "
    "182,471 / 21,772 / 85,652，`map.html` 补第 417、418 两行并续链尾、`now.html` 四卡换 422–419、"
    "台账句到 `round-422.md`，`index.html` 的 `Latest` 续 R421、R422 两段 | "
    "两支载荷 `91e831d`、`a2bd53f` 各挂一支 runner，索引数据 `620b412`、站点数据 `74d96b4`；"
    "建档 6,412（`969f1fd`），`docs/rounds/` 到三百八十八份；十六页合计 525,855 → 527,829。 |"
)

ROW421 = (
    "| 421 | 主页 `docs/ci/r424-ledgers.py`、`.github/workflows/r424-ledgers.yml`、"
    "`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、"
    "`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-424.md` | "
    "这一轮将五份描述型台账对齐到 R423 截面：核对单 167,476 → 170,364（新起 `### Round 423` 章）、"
    "短链总账 87,373 → 87,989（时点句 Round 423／527,829）、阅读地图 129,182 → 129,841、"
    "导航审计 88,443 → 89,417、对账页 8,351 → 8,424；五份合计 480,825 → 486,035 | "
    "五份台账由单支载荷 `8bd96eb` 一笔改完 → 数据 `3613ddb`；建档 6,612（`5e85fe2`，字节与 sha1 双等）；"
    "`docs/rounds/` 到三百八十九份；十六页合计仍 527,829。 |"
)

M420 = (
    "| 420 | 2027-01-02 | [round-423.md](round-423.md) | "
    "将 R421、R422 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 225,382 / 205,093 → "
    "227,061 / 206,215、份数句到三百八十四份；站点三页 181,061 / 21,897 / 84,963 → "
    "182,471 / 21,772 / 85,652，`map.html` 补第 417、418 两行并续链尾、`now.html` 四卡换 422–419、"
    "台账句到 `round-422.md`，`index.html` 续 R421 与 R422 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`620b412` / `74d96b4`）；建档 6,412（`969f1fd`），"
    "`docs/rounds/` 到三百八十八份；十六页合计 525,855 → 527,829 |"
)

M421 = (
    "| 421 | 2027-01-02 | [round-424.md](round-424.md) | "
    "将五份描述型台账对齐到 R423 截面：核对单 167,476 → 170,364（新起 `### Round 423` 章）、"
    "短链总账 87,373 → 87,989、阅读地图 129,182 → 129,841、导航审计 88,443 → 89,417、"
    "对账页 8,351 → 8,424；五份合计 480,825 → 486,035 | "
    "一笔数据：五份台账同一支载荷同 runner（`8bd96eb` → `3613ddb`）、建档 6,612"
    "（`5e85fe2`，字节与 sha1 双等）；`docs/rounds/` 到三百八十九份；十六页仍 527,829 |"
)


def main() -> int:
    dry = os.environ.get("DRY") == "1"

    tail_raw = TAIL.read_text(encoding="utf-8")
    main_raw = MAIN.read_text(encoding="utf-8")
    t0, m0 = len(tail_raw.encode()), len(main_raw.encode())
    print("改前：index-tail %d / README %d" % (t0, m0))
    assert t0 == EXPECT_TAIL, "index-tail 改前字节不是 %d" % EXPECT_TAIL
    assert m0 == EXPECT_MAIN, "README 改前字节不是 %d" % EXPECT_MAIN

    A = tail_raw.split("\n")
    assert A[278].startswith("| 419 |"), repr(A[278][:20])
    assert A[279] == "", repr(A[279])
    assert A[277].startswith("| 418 |"), repr(A[277][:20])
    assert A.count(ROW420) == 0 and A.count(ROW421) == 0

    B = main_raw.split("\n")
    assert B[405].startswith("| 419 |"), repr(B[405][:20])
    assert B[406] == "", repr(B[406])
    assert B[404].startswith("| 418 |"), repr(B[404][:20])
    assert B.count(M420) == 0 and B.count(M421) == 0

    tA = A[:279] + [ROW420, ROW421] + A[279:]
    old_phrase = "Round 36 到 Round 418，共三百八十四份"
    new_phrase = "Round 36 到 Round 420，共三百八十六份"
    tB = B[:406] + [M420, M421] + B[406:]
    joined = "\n".join(tB)
    assert joined.count(old_phrase) == 1, joined.count(old_phrase)
    joined = joined.replace(old_phrase, new_phrase)
    assert joined.count(old_phrase) == 0
    assert "\n".join(tA).count(ROW420) == 1

    out_tail, out_main = "\n".join(tA), joined
    t1, m1 = len(out_tail.encode()), len(out_main.encode())
    print("改后：index-tail %d (%+d，%d 元素) / README %d (%+d，%d 元素)"
          % (t1, t1 - t0, len(tA), m1, m1 - m0, len(tB)))
    print("新行宽：ROW420 %d / ROW421 %d / M420 %d / M421 %d"
          % (len(ROW420.encode()), len(ROW421.encode()),
             len(M420.encode()), len(M421.encode())))
    print("尾三条：%r / %r / %r" % (tA[-3][:40], tA[-2][:40], tA[-1][:40]))

    if dry:
        print("DRY：不落盘")
        return 0
    TAIL.write_text(out_tail, encoding="utf-8")
    MAIN.write_text(out_main, encoding="utf-8")
    print("已落盘")
    return 0


if __name__ == "__main__":
    sys.exit(main())
