#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R434 台账B支：阅读地图换时点与五层表、导航审计续复算句、对账页补 R433 一行。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SA = ROOT / 'docs/rounds/sums-audit.md'

FINAL = {'pc': 186938, 'sl': 91092, 'rm': 132971, 'na': 93943, 'sa': 8789}

IN = {
    'rm': (132389, '40e07814713785658f9d3fb8426bd40bb58651db'),
    'na': (93255, 'a671284852e58c372a172d9601dedfc1da7fbc29'),
    'sa': (8716, 'd7f2526d0e3cac5e398b47474e36e7da00fe5a95'),
}
OUT = {
    'rm': (132971, 'eeb14d805b858a663ca00a3f13ca713972623c6c'),
    'na': (93943, '94bdb1188ae5abbf74fa81856b76ff97de694d8d'),
    'sa': (8789, '5153151d5306fd3d94d565f7efa1f4f3c476daf8'),
}

RM_BULLET = ('Round 433 索引与站点各一笔（索引 `72fe243`、站点 `509d0cb`）：'
             '补记页 233,745 → 235,716、主索引 210,840 → 212,025，表体止于第 429 行、表行二百八十条，份数句到三百九十四份；'
             '站点三页到 189,600 / 21,793 / 89,243，`map.html` 表后句推到「第 428 行」并续链尾 68 字节，'
             '`now.html` 四卡换 432–429、台账句五处等长换；十六页 538,570（三页 300,636）。'
             '这一笔同时将五份描述型台账推到 R433 截面，其中核对单到 {pc}、短链总账到 {sl}，另三份随本页同笔换值。')

R433_RECALC = 'R433 复算 538,570（三页净涨 2,288：`map.html` 1,574、`now.html` −13、`index.html` 727）。'

NA_BULLET = ('Round 433 索引与站点两笔（索引 `72fe243`、站点 `509d0cb`）：'
             '`map.html` 接上第 427、428 两行（788 与 718 字节）到 189,600，`</table>` 随两行下移到第 607 行，'
             '表后句句首推到「第 428 行」，链尾那句从 82 字节接到 150；'
             '`now.html` 四张卡进 432 与 431 两张（465 与 510），退掉 428 与 427 两张（478 与 510，合计 988），'
             '卡片净减 13、台账句五处等长换，整页净减 13 到 21,793；'
             '`index.html` 的 `Latest` 段续 R431 与 R432 两段共 727 字节到 89,243；十六页合计 536,282 → 538,570。')

SA_ROW = '| R433 | `509d0cb` | 89,243 | 189,600 | 21,793 | 538,570 | 538,570 | 0 |'


def edit_rm(lines, s):
    assert lines[4].startswith('表里的字节数是 2027-01-02 当轮（Round 431）'), lines[4][:40]
    assert '| 88,516 | `f59ea1d` |' in lines[12], lines[12][:60]
    assert '| 188,026 | `f59ea1d` |' in lines[19], lines[19][:60]
    assert '| 21,806 | `f59ea1d` |' in lines[20], lines[20][:60]
    assert lines[50].startswith('| 主索引 | 同仓 `docs/rounds/README.md` | 210,840 字节 | 一轮一行，表体止于第 427 行 |'), lines[50]
    assert '233,745 字节，表行二百七十八条（含表头两行，数据 153–427' in lines[51], lines[51][:80]
    assert '| 表体止于第 426 行 |' in lines[52], lines[52][:80]
    assert '（183,694 字节）' in lines[54] and '（90,456 字节）' in lines[54], lines[54][:80]
    assert lines[538].startswith('Round 431 索引与站点各一笔'), lines[538][:40]
    out = lines[:]
    out[4] = out[4].replace('Round 431', 'Round 433')
    out[12] = out[12].replace('| 88,516 | `f59ea1d` |', '| 89,243 | `509d0cb` |')
    out[19] = out[19].replace('| 188,026 | `f59ea1d` |', '| 189,600 | `509d0cb` |')
    out[20] = out[20].replace('| 21,806 | `f59ea1d` |', '| 21,793 | `509d0cb` |')
    out[50] = out[50].replace('210,840 字节', '212,025 字节').replace('第 427 行', '第 429 行')
    out[51] = (out[51].replace('233,745 字节', '235,716 字节')
               .replace('表行二百七十八条', '表行二百八十条')
               .replace('数据 153–427', '数据 153–429'))
    out[52] = out[52].replace('第 426 行', '第 428 行')
    out[54] = (out[54].replace('（183,694 字节）', '（%s 字节）' % format(s['pc'], ','))
               .replace('（90,456 字节）', '（%s 字节）' % format(s['sl'], ',')))
    out = out[:539] + [RM_BULLET.format(pc=format(s['pc'], ','), sl=format(s['sl'], ','))] + out[539:]
    return NL.join(out)


def edit_na(lines, s):
    assert lines[55].endswith('R431 复算 536,282（三页净涨 2,075：`map.html` 1,392、`now.html` −21、`index.html` 704）。'), lines[55][-90:]
    assert lines[284].startswith('Round 431 索引与站点两笔'), lines[284][:40]
    assert lines[285] == '', repr(lines[285])
    out = lines[:]
    out[55] = out[55] + R433_RECALC
    out = out[:285] + [NA_BULLET] + out[285:]
    return NL.join(out)


def edit_sa(lines, s):
    assert lines[94].startswith('| R431 | `f59ea1d` |'), lines[94]
    assert lines[95] == '', repr(lines[95])
    out = lines[:95] + [SA_ROW] + lines[95:]
    return NL.join(out)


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
    assert sum(FINAL.values()) == 513733, sum(FINAL.values())
    if dry:
        print('DRY：不落盘')
        return 0
    for k in ('rm', 'na', 'sa'):
        paths[k].write_text(out[k], encoding='utf-8')
    print('已落盘三份')
    return 0


if __name__ == '__main__':
    sys.exit(main())
