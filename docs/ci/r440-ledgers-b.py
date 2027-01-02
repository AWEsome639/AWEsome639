#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R440 台账B支：阅读地图换时点与五层表、导航审计续复算句、对账页补 R439 一行。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SA = ROOT / 'docs/rounds/sums-audit.md'

FINAL = {'pc': 196395, 'sl': 92968, 'rm': 134770, 'na': 96035, 'sa': 9008}

IN = {
    'rm': (134176, '4c4ff02128d1591ab8d59b715aa61abf64d89ede'),
    'na': (95334, '443d3bc0e55968664dda9752dd8b11487e83ec16'),
    'sa': (8935, 'f1e0f1add7150cebbbeb60645662a834720ae5f8'),
}
OUT = {
    'rm': (134770, '83f032c319b4a01d275d2948fe4db3548609eeae'),
    'na': (96035, '6016857cf2e81bf9de2c071ee508d1caedae2388'),
    'sa': (9008, '548d582b9464352fca6788c97cd09dbc79883843'),
}

R439_RECALC = 'R439 复算 545,006（三页净涨 2,105：`map.html` 1,437、`now.html` −31、`index.html` 699）。'

RM_BULLET = ('Round 439 索引与站点各一笔（索引 `0f4428c`、站点 `d1619a8`）：'
             '补记页 239,141 → 240,836、主索引 214,204 → 215,273，表体止于第 435 行、表行二百八十六条，份数句到四百份；'
             '站点三页到 193,939 / 21,765 / 91,368，`map.html` 表后句推到「第 434 行」并续链尾 68 字节，'
             '`now.html` 四卡换 438–435、台账句中文数字少一字三字节；十六页 545,006（三页 307,072）。'
             '这一笔同时将五份描述型台账推到 R439 截面，其中核对单到 {pc}、短链总账到 {sl}，另三份随本页同笔换值。')

NA_BULLET = ('Round 439 索引与站点两笔（索引 `0f4428c`、站点 `d1619a8`）：'
             '`map.html` 接上第 433、434 两行（650 与 717 字节）到 193,939，`</table>` 随两行下移到第 612 行，'
             '表后句句首推到「第 434 行」，链尾那句从 150 字节接到 218；'
             '`now.html` 四张卡进 438 与 437 两张（465 与 482），退掉 436 与 435 两张（465 与 510，合计 975），'
             '卡片净减 28、台账句中文数字少一字三字节，整页 −31 到 21,765；'
             '`index.html` 的 `Latest` 段续 R437 与 R438 两段共 699 字节到 91,368；十六页合计 542,901 → 545,006。')

SA_ROW = '| R439 | `d1619a8` | 91,368 | 193,939 | 21,765 | 545,006 | 545,006 | 0 |'


def edit_rm(lines, s):
    assert lines[4].startswith('表里的字节数是 2027-01-02 当轮（Round 437）'), lines[4][:40]
    assert '| 90,669 | `2e7524d` |' in lines[12], lines[12][:60]
    assert '| 192,502 | `2e7524d` |' in lines[19], lines[19][:60]
    assert '| 21,796 | `2e7524d` |' in lines[20], lines[20][:60]
    assert '| 214,204 字节 | 一轮一行，表体止于第 433 行 |' in lines[50], lines[50][:80]
    assert '239,141 字节，表行二百八十四条（含表头两行，数据 153–433' in lines[51], lines[51][:80]
    assert '| 表体止于第 432 行 |' in lines[52], lines[52][:80]
    assert '（193,114 字节）' in lines[54] and '（92,340 字节）' in lines[54], lines[54][:80]
    assert lines[541].startswith('Round 437 索引与站点各一笔'), lines[541][:40]
    assert lines[542] == '', repr(lines[542])
    out = lines[:]
    out[4] = out[4].replace('Round 437', 'Round 439')
    out[12] = out[12].replace('| 90,669 | `2e7524d` |', '| 91,368 | `d1619a8` |')
    out[19] = out[19].replace('| 192,502 | `2e7524d` |', '| 193,939 | `d1619a8` |')
    out[20] = out[20].replace('| 21,796 | `2e7524d` |', '| 21,765 | `d1619a8` |')
    out[50] = out[50].replace('214,204 字节', '215,273 字节').replace('第 433 行', '第 435 行')
    out[51] = (out[51].replace('239,141 字节', '240,836 字节')
               .replace('表行二百八十四条', '表行二百八十六条')
               .replace('数据 153–433', '数据 153–435'))
    out[52] = out[52].replace('第 432 行', '第 434 行')
    out[54] = (out[54].replace('（193,114 字节）', '（%s 字节）' % format(s['pc'], ','))
               .replace('（92,340 字节）', '（%s 字节）' % format(s['sl'], ',')))
    return NL.join(out[:542] + [RM_BULLET.format(pc=format(s['pc'], ','), sl=format(s['sl'], ','))] + out[542:])


def edit_na(lines, s):
    assert lines[55].endswith('R437 复算 542,901（三页净涨 2,108：`map.html` 1,437、`now.html` −28、`index.html` 699）。'), lines[55][-90:]
    assert lines[287].startswith('Round 437 索引与站点两笔'), lines[287][:40]
    assert lines[288] == '', repr(lines[288])
    out = lines[:]
    out[55] = out[55] + R439_RECALC
    return NL.join(out[:288] + [NA_BULLET] + out[288:])


def edit_sa(lines, s):
    assert lines[97].startswith('| R437 | `2e7524d` |'), lines[97]
    assert lines[98] == '', repr(lines[98])
    return NL.join(lines[:98] + [SA_ROW] + lines[98:])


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
        if OUT is not None:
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
