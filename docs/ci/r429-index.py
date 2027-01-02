#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R429 索引笔：补记页与主索引各接第 424、425 两行，份数句推到三百九十份。

只加不删。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / "docs/rounds/index-tail.md"
MAIN = ROOT / "docs/rounds/README.md"

EXPECT_TAIL = 230380
EXPECT_MAIN = 208518

ROW424 = (
    "| 424 | 站点 `map.html`、`now.html`、`index.html`、`ci/r427-site.py`、"
    "`.github/workflows/r427-site.yml`；主页 `docs/ci/r427-index.py`、"
    "`.github/workflows/r427-index.yml`、`docs/rounds/index-tail.md`、"
    "`docs/rounds/README.md`、`docs/rounds/round-427.md` | "
    "这一轮将 R425、R426 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 228,722 / 207,368 → "
    "230,380 / 208,518、份数句到三百八十八份；站点三页 183,856 / 21,791 / 86,380 → "
    "185,241 / 21,801 / 87,108，`map.html` 补第 421、422 两行并续链尾、`now.html` 四卡换 426–423、"
    "台账句到 `round-426.md`，`index.html` 的 `Latest` 续 R425、R426 两段 | "
    "两支载荷 `c3c3d43`、`8aba8b8` 各挂一支 runner，索引数据 `c9e515c`、站点数据 `7cb8e92`；"
    "建档 8,116（`13fff0d`），`docs/rounds/` 到三百九十二份；十六页合计 529,961 → 532,084。 |"
)

ROW425 = (
    "| 425 | 主页 `docs/ci/r428-ledgers.py`、`.github/workflows/r428-ledgers.yml`、"
    "`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、"
    "`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-428.md` | "
    "这一轮将五份描述型台账对齐到 R427 截面：核对单 173,354 → 176,555（新起 `### Round 427` 章）、"
    "短链总账 88,601 → 89,213（时点句 Round 427／532,084）、阅读地图 130,627 → 131,189、"
    "导航审计 90,483 → 91,549、对账页 8,497 → 8,570；五份合计 491,562 → 497,076 | "
    "五份台账由单支载荷 `b138e89` 一笔改完 → 数据 `c97ee69`；建档 6,486（`8b8f70d`，字节相等、"
    "sha1 曾因「把→将」不等，已按仓库版回写）；`docs/rounds/` 到三百九十三份；十六页合计仍 532,084。 |"
)

M424 = (
    "| 424 | 2027-01-02 | [round-427.md](round-427.md) | "
    "将 R425、R426 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 228,722 / 207,368 → "
    "230,380 / 208,518、份数句到三百八十八份；站点三页 183,856 / 21,791 / 86,380 → "
    "185,241 / 21,801 / 87,108，`map.html` 补第 421、422 两行并续链尾、`now.html` 四卡换 426–423、"
    "台账句到 `round-426.md`，`index.html` 续 R425 与 R426 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`c9e515c` / `7cb8e92`）；建档 8,116（`13fff0d`），"
    "`docs/rounds/` 到三百九十二份；十六页合计 529,961 → 532,084 |"
)

M425 = (
    "| 425 | 2027-01-02 | [round-428.md](round-428.md) | "
    "将五份描述型台账对齐到 R427 截面：核对单 173,354 → 176,555（新起 `### Round 427` 章）、"
    "短链总账 88,601 → 89,213、阅读地图 130,627 → 131,189、导航审计 90,483 → 91,549、"
    "对账页 8,497 → 8,570；五份合计 491,562 → 497,076 | "
    "一笔数据：五份台账同一支载荷同 runner（`b138e89` → `c97ee69`）、建档 6,486"
    "（`8b8f70d`，字节相等、sha1 经「把→将」订正）；`docs/rounds/` 到三百九十三份；十六页仍 532,084 |"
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
    assert A[281].startswith("| 422 |"), repr(A[281][:20])
    assert A[282].startswith("| 423 |"), repr(A[282][:20])
    assert A[283] == "", repr(A[283])
    assert A[284].startswith("> 订正（Round 284）"), repr(A[284][:20])
    assert A.count(ROW424) == 0 and A.count(ROW425) == 0

    B = main_raw.split("\n")
    assert B[408].startswith("| 422 |"), repr(B[408][:20])
    assert B[409].startswith("| 423 |"), repr(B[409][:20])
    assert B[410] == "", repr(B[410])
    assert B.count(M424) == 0 and B.count(M425) == 0

    tA = A[:283] + [ROW424, ROW425] + A[283:]
    old_phrase = "Round 36 到 Round 422，共三百八十八份"
    new_phrase = "Round 36 到 Round 424，共三百九十份"
    tB = B[:410] + [M424, M425] + B[410:]
    joined = "\n".join(tB)
    assert joined.count(old_phrase) == 1, joined.count(old_phrase)
    joined = joined.replace(old_phrase, new_phrase)
    assert joined.count(old_phrase) == 0
    assert "\n".join(tA).count(ROW424) == 1
    assert joined.count("[round-428.md](round-428.md)") == 1

    out_tail, out_main = "\n".join(tA), joined
    t1, m1 = len(out_tail.encode()), len(out_main.encode())
    print("改后：index-tail %d (%+d，%d 元素) / README %d (%+d，%d 元素)"
          % (t1, t1 - t0, len(tA), m1, m1 - m0, len(tB)))
    print("新行宽：ROW424 %d / ROW425 %d / M424 %d / M425 %d"
          % (len(ROW424.encode()), len(ROW425.encode()),
             len(M424.encode()), len(M425.encode())))
    print("插前：%r / %r" % (tA[281][:24], tA[282][:24]))
    print("插后：%r / %r / %r / %r" % (tA[283][:24], tA[284][:24], tA[285][:8], tA[286][:24]))
    print("README 插前：%r / %r → 插后：%r / %r / %r"
          % (tB[408][:20], tB[409][:20], tB[410][:20], tB[411][:20], tB[412][:12]))

    if dry:
        print("DRY：不落盘")
        return 0
    TAIL.write_text(out_tail, encoding="utf-8")
    MAIN.write_text(out_main, encoding="utf-8")
    print("已落盘")
    return 0


if __name__ == "__main__":
    sys.exit(main())
