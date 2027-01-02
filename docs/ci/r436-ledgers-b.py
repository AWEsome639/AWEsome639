#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R436 台账B支：阅读地图换时点与五层表、导航审计续复算句、对账页补 R435 一行。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SA = ROOT / 'docs/rounds/sums-audit.md'

FINAL = {'pc': 189981, 'sl': 91707, 'rm': 133567, 'na': 94628, 'sa': 8862}

IN = {
    'rm': (132971, 'eeb14d805b858a663ca00a3f13ca713972623c6c'),
    'na': (93943, '94bdb1188ae5abbf74fa81856b76ff97de694d8d'),
    'sa': (8789, '5153151d5306fd3d94d565f7efa1f4f3c476daf8'),
}
OUT = {
    'rm': (133567, '6239ba41890fda0bb5e0806d18b5c34da7dd9105'),
    'na': (94628, 'ccba50311cf5b5f2bd01c6bc98dbe0e4887f3e50'),
    'sa': (8862, 'a69d35ec6006d4fd2105cfc381d5ead394729e7d'),
}

R435_RECALC = 'R435 复算 540,793（三页净涨 2,223：`map.html` 1,465、`now.html` 31、`index.html` 727）。'

RM_BULLET = ('Round 435 索引与站点各一笔（索引 `93ed894`、站点 `149a4ab`）：'
             '补记页 235,716 → 237,450、主索引 212,025 → 213,132，表体止于第 431 行、表行二百八十二条，份数句到三百九十六份；'
             '站点三页到 191,065 / 21,824 / 89,970，`map.html` 表后句推到「第 430 行」并续链尾 68 字节，'
             '`now.html` 四卡换 434–431、台账句五处换字净减 3；十六页 540,793（三页 302,859）。'
             '这一笔同时将五份描述型台账推到 R435 截面，其中核对单到 {pc}、短链总账到 {sl}，另三份随本页同笔换值。')

NA_BULLET = ('Round 435 索引与站点两笔（索引 `93ed894`、站点 `149a4ab`）：'
             '`map.html` 接上第 429、430 两行（678 与 717 字节）到 191,065，`</table>` 随两行下移到第 608 行，'
             '表后句句首推到「第 430 行」，链尾那句从 82 字节接到 150；'
             '`now.html` 四张卡进 434 与 433 两张（465 与 510），退掉 430 与 429 两张（431 与 510，合计 941），'
             '卡片净加 34、台账句五处换字净减 3，整页 +31 到 21,824；'
             '`index.html` 的 `Latest` 段续 R433 与 R434 两段共 727 字节到 89,970；十六页合计 538,570 → 540,793。')

SA_ROW = '| R435 | `149a4ab` | 89,970 | 191,065 | 21,824 | 540,793 | 540,793 | 0 |'


def edit_rm(lines, s):
    assert lines[4].startswith('表里的字节数是 2027-01-02 当轮（Round 433）'), lines[4][:40]
    assert '| 89,243 | `509d0cb` |' in lines[12], lines[12][:60]
    assert '| 189,600 | `509d0cb` |' in lines[19], lines[19][:60]
    assert '| 21,793 | `509d0cb` |' in lines[20], lines[20][:60]
    assert '| 212,025 字节 | 一轮一行，表体止于第 429 行 |' in lines[50], lines[50][:80]
    assert '235,716 字节，表行二百八十条（含表头两行，数据 153–429' in lines[51], lines[51][:80]
    assert '| 表体止于第 428 行 |' in lines[52], lines[52][:80]
    assert '（186,938 字节）' in lines[54] and '（91,092 字节）' in lines[54], lines[54][:80]
    assert lines[539].startswith('Round 433 索引与站点各一笔'), lines[539][:40]
    out = lines[:]
    out[4] = out[4].replace('Round 433', 'Round 435')
    out[12] = out[12].replace('| 89,243 | `509d0cb` |', '| 89,970 | `149a4ab` |')
    out[19] = out[19].replace('| 189,600 | `509d0cb` |', '| 191,065 | `149a4ab` |')
    out[20] = out[20].replace('| 21,793 | `509d0cb` |', '| 21,824 | `149a4ab` |')
    out[50] = out[50].replace('212,025 字节', '213,132 字节').replace('第 429 行', '第 431 行')
    out[51] = (out[51].replace('235,716 字节', '237,450 字节')
               .replace('表行二百八十条', '表行二百八十二条')
               .replace('数据 153–429', '数据 153–431'))
    out[52] = out[52].replace('第 428 行', '第 430 行')
    out[54] = (out[54].replace('（186,938 字节）', '（%s 字节）' % format(s['pc'], ','))
               .replace('（91,092 字节）', '（%s 字节）' % format(s['sl'], ',')))
    return NL.join(out[:540] + [RM_BULLET.format(pc=format(s['pc'], ','), sl=format(s['sl'], ','))] + out[540:])


def edit_na(lines, s):
    assert lines[55].endswith('R433 复算 538,570（三页净涨 2,288：`map.html` 1,574、`now.html` −13、`index.html` 727）。'), lines[55][-90:]
    assert lines[285].startswith('Round 433 索引与站点两笔'), lines[285][:40]
    assert lines[286] == '', repr(lines[286])
    out = lines[:]
    out[55] = out[55] + R435_RECALC
    return NL.join(out[:286] + [NA_BULLET] + out[286:])


def edit_sa(lines, s):
    assert lines[95].startswith('| R433 | `509d0cb` |'), lines[95]
    assert lines[96] == '', repr(lines[96])
    return NL.join(lines[:96] + [SA_ROW] + lines[96:])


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
