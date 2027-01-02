#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R431 索引笔：补记页与主索引各接第 426、427 两行，份数句推到三百九十二份。

只在表体末尾追加，不改既有行。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

EXPECT_TAIL = 232091
EXPECT_MAIN = 209691

NL = chr(10)

ROW426 = (
    '| 426 | 站点 `map.html`、`now.html`、`index.html`、`ci/r429-site.py`、'
    '`.github/workflows/r429-site.yml`；主页 `docs/ci/r429-index.py`、'
    '`.github/workflows/r429-index.yml`、`docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/rounds/round-429.md` | '
    '这一轮将 R427、R428 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 230,380 / 208,518 → '
    '232,091 / 209,691、份数句到三百九十份；站点三页 185,241 / 21,801 / 87,108 → '
    '186,634 / 21,827 / 87,812，`map.html` 补第 423、424 两行并续链尾、`now.html` 四卡换 428–425、'
    '台账句到 `round-428.md`，`index.html` 的 `Latest` 续 R427、R428 两段 | '
    '两支载荷 `f131ac3`、`a13277f` 各挂一支 runner，索引数据 `4d1cfe3`、站点数据 `3e1df9e`；'
    '建档 8,157（`752b6a2`），`docs/rounds/` 到三百九十四份；十六页合计 532,084 → 534,207。 |'
)

ROW427 = (
    '| 427 | 主页 `docs/ci/r430-ledgers.py`、`.github/workflows/r430-ledgers.yml`、'
    '`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、'
    '`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-430.md` | '
    '这一轮将五份描述型台账对齐到 R429 截面：核对单 176,555 → 180,034（新起 `### Round 429` 章）、'
    '短链总账 89,213 → 89,825（时点句 Round 429／534,207）、阅读地图 131,189 → 131,748、'
    '导航审计 91,549 → 92,571、对账页 8,570 → 8,643；五份合计 497,076 → 502,821 | '
    '五份台账由单支载荷 `744c481` 一笔改完 → 数据 `eec3461`；建档 7,004（`adec7b3`，'
    'sha1 `f7f6240488`）；`docs/rounds/` 到三百九十五份；十六页合计仍 534,207。 |'
)

M426 = (
    '| 426 | 2027-01-02 | [round-429.md](round-429.md) | '
    '将 R427、R428 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 230,380 / 208,518 → '
    '232,091 / 209,691、份数句到三百九十份；站点三页 185,241 / 21,801 / 87,108 → '
    '186,634 / 21,827 / 87,812，`map.html` 补第 423、424 两行并续链尾、`now.html` 四卡换 428–425、'
    '台账句到 `round-428.md`，`index.html` 续 R427 与 R428 两段 | '
    '两支载荷加两支 runner，数据两笔落库（`4d1cfe3` / `3e1df9e`）；建档 8,157（`752b6a2`），'
    '`docs/rounds/` 到三百九十四份；十六页合计 532,084 → 534,207 |'
)

M427 = (
    '| 427 | 2027-01-02 | [round-430.md](round-430.md) | '
    '将五份描述型台账对齐到 R429 截面：核对单 176,555 → 180,034（新起 `### Round 429` 章）、'
    '短链总账 89,213 → 89,825、阅读地图 131,189 → 131,748、导航审计 91,549 → 92,571、'
    '对账页 8,570 → 8,643；五份合计 497,076 → 502,821 | '
    '一笔数据：五份台账同一支载荷同 runner（`744c481` → `eec3461`）、建档 7,004（`adec7b3`，'
    'sha1 `f7f6240488`）；`docs/rounds/` 到三百九十五份；十六页仍 534,207 |'
)


def main() -> int:
    dry = os.environ.get('DRY') == '1'

    tail_raw = TAIL.read_text(encoding='utf-8')
    main_raw = MAIN.read_text(encoding='utf-8')
    t0, m0 = len(tail_raw.encode()), len(main_raw.encode())
    print('改前：index-tail %d / README %d' % (t0, m0))
    assert t0 == EXPECT_TAIL, 'index-tail 改前字节不是 %d' % EXPECT_TAIL
    assert m0 == EXPECT_MAIN, 'README 改前字节不是 %d' % EXPECT_MAIN

    A = tail_raw.split(NL)
    assert len(A) == 314, len(A)
    assert A[283].startswith('| 424 |'), repr(A[283][:20])
    assert A[284].startswith('| 425 |'), repr(A[284][:20])
    assert A[285] == '', repr(A[285])
    assert A[286].startswith('> 订正（Round 284）'), repr(A[286][:20])
    assert A.count(ROW426) == 0 and A.count(ROW427) == 0

    B = main_raw.split(NL)
    assert len(B) == 535, len(B)
    assert B[410].startswith('| 424 |'), repr(B[410][:20])
    assert B[411].startswith('| 425 |'), repr(B[411][:20])
    assert B[412] == '', repr(B[412])
    assert B[413].startswith('<p align="center"><img'), repr(B[413][:24])
    assert B.count(M426) == 0 and B.count(M427) == 0

    tA = A[:285] + [ROW426, ROW427] + A[285:]
    old_phrase = 'Round 36 到 Round 424，共三百九十份'
    new_phrase = 'Round 36 到 Round 426，共三百九十二份'
    joined = NL.join(B[:412] + [M426, M427] + B[412:])
    assert joined.count(old_phrase) == 1, joined.count(old_phrase)
    joined = joined.replace(old_phrase, new_phrase)
    assert joined.count(old_phrase) == 0
    out_tail = NL.join(tA)
    assert out_tail.count(ROW426) == 1 and out_tail.count(ROW427) == 1
    assert joined.count('[round-430.md](round-430.md)') == 1
    assert len(tA) == 316 and len(joined.split(NL)) == 537

    t1, m1 = len(out_tail.encode()), len(joined.encode())
    print('改后：index-tail %d (%+d，%d 元素) / README %d (%+d，%d 元素)'
          % (t1, t1 - t0, len(tA), m1, m1 - m0, len(joined.split(NL))))
    print('新行宽：ROW426 %d / ROW427 %d / M426 %d / M427 %d'
          % (len(ROW426.encode()), len(ROW427.encode()),
             len(M426.encode()), len(M427.encode())))
    print('插前：%r / %r → 插后：%r / %r / %r'
          % (tA[283][:20], tA[284][:20], tA[285][:20], tA[286][:20], tA[287][:12]))
    print('README 插后：%r / %r / %r'
          % (joined.split(NL)[412][:20], joined.split(NL)[413][:20],
             joined.split(NL)[414][:12]))

    if dry:
        print('DRY：不落盘')
        return 0
    TAIL.write_text(out_tail, encoding='utf-8')
    MAIN.write_text(joined, encoding='utf-8')
    print('已落盘')
    return 0


if __name__ == '__main__':
    sys.exit(main())
