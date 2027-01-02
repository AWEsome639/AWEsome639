#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R438 台账B支：阅读地图换时点与五层表、导航审计续复算句、对账页补 R437 一行。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SA = ROOT / 'docs/rounds/sums-audit.md'

FINAL = {'pc': 193114, 'sl': 92340, 'rm': 134176, 'na': 95334, 'sa': 8935}

IN = {
    'rm': (133567, '6239ba41890fda0bb5e0806d18b5c34da7dd9105'),
    'na': (94628, 'ccba50311cf5b5f2bd01c6bc98dbe0e4887f3e50'),
    'sa': (8862, 'a69d35ec6006d4fd2105cfc381d5ead394729e7d'),
}
OUT = {
    'rm': (134176, '4c4ff02128d1591ab8d59b715aa61abf64d89ede'),
    'na': (95334, '443d3bc0e55968664dda9752dd8b11487e83ec16'),
    'sa': (8935, 'f1e0f1add7150cebbbeb60645662a834720ae5f8'),
}

R437_RECALC = 'R437 复算 542,901（三页净涨 2,108：`map.html` 1,437、`now.html` −28、`index.html` 699）。'

RM_BULLET = ('Round 437 索引与站点各一笔（索引 `477a379`、站点 `2e7524d`）：'
             '补记页 237,450 → 239,141、主索引 213,132 → 214,204，表体止于第 433 行、表行二百八十四条，份数句到三百九十八份；'
             '站点三页到 192,502 / 21,796 / 90,669，`map.html` 表后句推到「第 432 行」并续链尾 68 字节，'
             '`now.html` 四卡换 436–433、台账句两处中文数字一减一加抵平；十六页 542,901（三页 304,967）。'
             '这一笔同时将五份描述型台账推到 R437 截面，其中核对单到 {pc}、短链总账到 {sl}，另三份随本页同笔换值。')

NA_BULLET = ('Round 437 索引与站点两笔（索引 `477a379`、站点 `2e7524d`）：'
             '`map.html` 接上第 431、432 两行（650 与 717 字节）到 192,502，`</table>` 随两行下移到第 610 行，'
             '表后句句首推到「第 432 行」，链尾那句从 82 字节接到 150；'
             '`now.html` 四张卡进 436 与 435 两张（465 与 482），退掉 434 与 433 两张（465 与 510，合计 975），'
             '卡片净减 28、台账句两处中文数字一减一加抵平，整页 −28 到 21,796；'
             '`index.html` 的 `Latest` 段续 R435 与 R436 两段共 699 字节到 90,669；十六页合计 540,793 → 542,901。')

SA_ROW = '| R437 | `2e7524d` | 90,669 | 192,502 | 21,796 | 542,901 | 542,901 | 0 |'


def edit_rm(lines, s):
    assert lines[4].startswith('表里的字节数是 2027-01-02 当轮（Round 435）'), lines[4][:40]
    assert '| 89,970 | `149a4ab` |' in lines[12], lines[12][:60]
    assert '| 191,065 | `149a4ab` |' in lines[19], lines[19][:60]
    assert '| 21,824 | `149a4ab` |' in lines[20], lines[20][:60]
    assert '| 213,132 字节 | 一轮一行，表体止于第 431 行 |' in lines[50], lines[50][:80]
    assert '237,450 字节，表行二百八十二条（含表头两行，数据 153–431' in lines[51], lines[51][:80]
    assert '| 表体止于第 430 行 |' in lines[52], lines[52][:80]
    assert '（189,981 字节）' in lines[54] and '（91,707 字节）' in lines[54], lines[54][:80]
    assert lines[540].startswith('Round 435 索引与站点各一笔'), lines[540][:40]
    out = lines[:]
    out[4] = out[4].replace('Round 435', 'Round 437')
    out[12] = out[12].replace('| 89,970 | `149a4ab` |', '| 90,669 | `2e7524d` |')
    out[19] = out[19].replace('| 191,065 | `149a4ab` |', '| 192,502 | `2e7524d` |')
    out[20] = out[20].replace('| 21,824 | `149a4ab` |', '| 21,796 | `2e7524d` |')
    out[50] = out[50].replace('213,132 字节', '214,204 字节').replace('第 431 行', '第 433 行')
    out[51] = (out[51].replace('237,450 字节', '239,141 字节')
               .replace('表行二百八十二条', '表行二百八十四条')
               .replace('数据 153–431', '数据 153–433'))
    out[52] = out[52].replace('第 430 行', '第 432 行')
    out[54] = (out[54].replace('（189,981 字节）', '（%s 字节）' % format(s['pc'], ','))
               .replace('（91,707 字节）', '（%s 字节）' % format(s['sl'], ',')))
    return NL.join(out[:541] + [RM_BULLET.format(pc=format(s['pc'], ','), sl=format(s['sl'], ','))] + out[541:])


def edit_na(lines, s):
    assert lines[55].endswith('R435 复算 540,793（三页净涨 2,223：`map.html` 1,465、`now.html` 31、`index.html` 727）。'), lines[55][-90:]
    assert lines[286].startswith('Round 435 索引与站点两笔'), lines[286][:40]
    assert lines[287] == '', repr(lines[287])
    out = lines[:]
    out[55] = out[55] + R437_RECALC
    return NL.join(out[:287] + [NA_BULLET] + out[287:])


def edit_sa(lines, s):
    assert lines[96].startswith('| R435 | `149a4ab` |'), lines[96]
    assert lines[97] == '', repr(lines[97])
    return NL.join(lines[:97] + [SA_ROW] + lines[97:])


def main() -> int:
    dry = os.environ.get('DRY') == '1'
    paths = {'rm': RM, 'na': NA, 'sa': SA}
    raw = {}
    for key in ('rm', 'na', 'sa'):
        b = paths[key].read_bytes()
        raw[key] = b
        print('改前 %s：%d 字节 %s' % (key, len(b), hashlib.sha1(b).hexdigest()))
        assert (len(b), hashlib.sha1(b).hexdigest()) == IN[key], (key, len(b), hashlib.sha1(b).hexdigest())
    out = {
        'rm': edit_rm(raw['rm'].decode().split(NL), FINAL),
        'na': edit_na(raw['na'].decode().split(NL), FINAL),
        'sa': edit_sa(raw['sa'].decode().split(NL), FINAL),
    }
    for k in ('rm', 'na', 'sa'):
        b = out[k].encode()
        print('终值 %s：%d 字节 %s' % (k, len(b), hashlib.sha1(b).hexdigest()))
        assert (len(b), hashlib.sha1(b).hexdigest()) == OUT[k], (k, len(b), hashlib.sha1(b).hexdigest())
        assert b.endswith(NL.encode()), k
    if dry:
        print('DRY：不落盘')
        return 0
    for k in ('rm', 'na', 'sa'):
        paths[k].write_text(out[k], encoding='utf-8')
    print('已落盘三份')
    return 0


if __name__ == '__main__':
    sys.exit(main())
