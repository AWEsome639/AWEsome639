#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R427 索引笔：补记页与主索引各接第 422、423 两行，份数句推到三百八十八份。

只加不删。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / "docs/rounds/index-tail.md"
MAIN = ROOT / "docs/rounds/README.md"

EXPECT_TAIL = 228722
EXPECT_MAIN = 207368

ROW422 = (
    "| 422 | 站点 `map.html`、`now.html`、`index.html`、`ci/r425-site.py`、"
    "`.github/workflows/r425-site.yml`；主页 `docs/ci/r425-index.py`、"
    "`.github/workflows/r425-index.yml`、`docs/rounds/index-tail.md`、"
    "`docs/rounds/README.md`、`docs/rounds/round-425.md` | "
    "这一轮将 R423、R424 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 227,061 / 206,215 → "
    "228,722 / 207,368、份数句到三百八十六份；站点三页 182,471 / 21,772 / 85,652 → "
    "183,856 / 21,791 / 86,380，`map.html` 补第 419、420 两行并续链尾、`now.html` 四卡换 424–421、"
    "台账句到 `round-424.md`，`index.html` 的 `Latest` 续 R423、R424 两段 | "
    "两支载荷 `864189d`、`58f6366` 各挂一支 runner，索引数据 `d73093d`、站点数据 `ad8de22`；"
    "建档 6,982（`fbe605d`），`docs/rounds/` 到三百九十份；十六页合计 527,829 → 529,961。 |"
)

ROW423 = (
    "| 423 | 主页 `docs/ci/r426-ledgers.py`、`.github/workflows/r426-ledgers.yml`、"
    "`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、"
    "`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-426.md` | "
    "这一轮将五份描述型台账对齐到 R425 截面：核对单 170,364 → 173,354（新起 `### Round 425` 章）、"
    "短链总账 87,989 → 88,601（时点句 Round 425／529,961）、阅读地图 129,841 → 130,627、"
    "导航审计 89,417 → 90,483、对账页 8,424 → 8,497；五份合计 486,035 → 491,562 | "
    "五份台账由单支载荷 `06e6699` 一笔改完 → 数据 `6e16cd5`；建档 6,718（`8735d11`，字节与 sha1 双等）；"
    "`docs/rounds/` 到三百九十一份；十六页合计仍 529,961。 |"
)

M422 = (
    "| 422 | 2027-01-02 | [round-425.md](round-425.md) | "
    "将 R423、R424 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 227,061 / 206,215 → "
    "228,722 / 207,368、份数句到三百八十六份；站点三页 182,471 / 21,772 / 85,652 → "
    "183,856 / 21,791 / 86,380，`map.html` 补第 419、420 两行并续链尾、`now.html` 四卡换 424–421、"
    "台账句到 `round-424.md`，`index.html` 续 R423 与 R424 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`d73093d` / `ad8de22`）；建档 6,982（`fbe605d`），"
    "`docs/rounds/` 到三百九十份；十六页合计 527,829 → 529,961 |"
)

M423 = (
    "| 423 | 2027-01-02 | [round-426.md](round-426.md) | "
    "将五份描述型台账对齐到 R425 截面：核对单 170,364 → 173,354（新起 `### Round 425` 章）、"
    "短链总账 87,989 → 88,601、阅读地图 129,841 → 130,627、导航审计 89,417 → 90,483、"
    "对账页 8,424 → 8,497；五份合计 486,035 → 491,562 | "
    "一笔数据：五份台账同一支载荷同 runner（`06e6699` → `6e16cd5`）、建档 6,718"
    "（`8735d11`，字节与 sha1 双等）；`docs/rounds/` 到三百九十一份；十六页仍 529,961 |"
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
    assert A[279].startswith("| 420 |"), repr(A[279][:20])
    assert A[280].startswith("| 421 |"), repr(A[280][:20])
    assert A[281] == "", repr(A[281])
    assert A.count(ROW422) == 0 and A.count(ROW423) == 0

    B = main_raw.split("\n")
    assert B[406].startswith("| 420 |"), repr(B[406][:20])
    assert B[407].startswith("| 421 |"), repr(B[407][:20])
    assert B[408] == "", repr(B[408])
    assert B.count(M422) == 0 and B.count(M423) == 0

    tA = A[:281] + [ROW422, ROW423] + A[281:]
    old_phrase = "Round 36 到 Round 420，共三百八十六份"
    new_phrase = "Round 36 到 Round 422，共三百八十八份"
    tB = B[:408] + [M422, M423] + B[408:]
    joined = "\n".join(tB)
    assert joined.count(old_phrase) == 1, joined.count(old_phrase)
    joined = joined.replace(old_phrase, new_phrase)
    assert joined.count(old_phrase) == 0
    assert "\n".join(tA).count(ROW422) == 1

    out_tail, out_main = "\n".join(tA), joined
    t1, m1 = len(out_tail.encode()), len(out_main.encode())
    print("改后：index-tail %d (%+d，%d 元素) / README %d (%+d，%d 元素)"
          % (t1, t1 - t0, len(tA), m1, m1 - m0, len(tB)))
    print("新行宽：ROW422 %d / ROW423 %d / M422 %d / M423 %d"
          % (len(ROW422.encode()), len(ROW423.encode()),
             len(M422.encode()), len(M423.encode())))
    print("尾段：%r / %r" % (tA[279][:24], tA[280][:24]))
    print("插后：%r / %r / %r / %r" % (tA[281][:24], tA[282][:24], tA[283][:6], tA[284][:24]))

    if dry:
        print("DRY：不落盘")
        return 0
    TAIL.write_text(out_tail, encoding="utf-8")
    MAIN.write_text(out_main, encoding="utf-8")
    print("已落盘")
    return 0


if __name__ == "__main__":
    sys.exit(main())
