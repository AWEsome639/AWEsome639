#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R432 台账B支载荷。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SA = ROOT / 'docs/rounds/sums-audit.md'

FINAL = {'pc': 183694, 'sl': 90456, 'rm': 132389, 'na': 93255, 'sa': 8716}

IN = {
    'rm': (131748, '0a43be22844e69bf3b32867fe6c297f4b0785f9d'),
    'na': (92571, '9719c81a810c118a055b0d3f53e2ca009972b61a'),
    'sa': (8643, '50cd14108e49918e030c67b014f28571eae491ca'),
}
OUT = {
    'rm': (132389, '40e07814713785658f9d3fb8426bd40bb58651db'),
    'na': (93255, 'a671284852e58c372a172d9601dedfc1da7fbc29'),
    'sa': (8716, 'd7f2526d0e3cac5e398b47474e36e7da00fe5a95'),
}

# ---- B 支：阅读地图 ----------------------------------------------------------
RM_BULLET = ('Round 431 索引与站点各一笔（索引 `77b02d5`、站点 `6aa95b3` 与订正 `f59ea1d`）：'
             '补记页 232,091 → 233,745、主索引 209,691 → 210,840，表体止于第 427 行、表行二百七十八条，份数句到三百九十二份；'
             '站点三页到 188,026 / 21,806 / 88,516，`map.html` 表后句推到「第 426 行」并补一句 68 字节，'
             '`now.html` 四卡换 430–427、台账句里那枚多出来的「百」由订正笔改回；十六页 536,282（三页 298,348）。'
             '这一笔同时将五份描述型台账推到 R431 截面，其中核对单到 {pc}、短链总账到 {sl}，另三份随本页同笔换值。')

# ---- B 支：导航审计 ----------------------------------------------------------
NA_TAIL_OLD = 'R429 复算 534,207（三页净涨 2,123：`map.html` 1,393、`now.html` 26、`index.html` 704）。'
NA_TAIL_NEW = ('R429 复算 534,207（三页净涨 2,123：`map.html` 1,393、`now.html` 26、`index.html` 704）。'
               'R431 复算 536,282（三页净涨 2,075：`map.html` 1,392、`now.html` −21、`index.html` 704）。')
NA_BULLET = ('Round 431 索引与站点两笔（索引 `77b02d5`、站点 `6aa95b3`）：'
             '`map.html` 接上第 425、426 两行（671 与 651 字节）到 188,026，`</table>` 随两行下移到第 605 行，'
             '表后句句首推到「第 426 行」，又在链尾前补一句 68 字节；'
             '`now.html` 四张卡进 430 与 429 两张（431 与 510），退掉 428 与 427 两张（455 与 510，合计 965），'
             '卡片净减 24、台账句长三字节，整页净减 21 到 21,806；'
             '`index.html` 的 `Latest` 段续 R429 与 R430 两段共 704 字节到 88,516；十六页合计 534,207 → 536,282。')

# ---- B 支：对账页 ------------------------------------------------------------
SA_ROW = '| R431 | `f59ea1d` | 88,516 | 188,026 | 21,806 | 536,282 | 536,282 | 0 |'

def edit_rm(lines, s):
    assert lines[4].startswith('表里的字节数是 2027-01-02 当轮（Round 429）'), lines[4][:40]
    assert '| 87,812 | `3e1df9e` |' in lines[12], lines[12][:60]
    assert '| 186,634 | `3e1df9e` |' in lines[19], lines[19][:60]
    assert '| 21,827 | `3e1df9e` |' in lines[20], lines[20][:60]
    assert lines[50].startswith('| 主索引 | 同仓 `docs/rounds/README.md` | 209,691 字节 | 一轮一行，表体止于第 425 行 |'), lines[50]
    assert '232,091 字节，表行二百七十六条（含表头两行，数据 153–425' in lines[51], lines[51][:80]
    assert '| 表体止于第 424 行 |' in lines[52], lines[52][:80]
    assert '（180,034 字节）' in lines[54] and '（89,825 字节）' in lines[54], lines[54][:80]
    assert lines[537].startswith('Round 429 索引与站点各一笔'), lines[537][:40]
    out = lines[:]
    out[4] = out[4].replace('Round 429', 'Round 431')
    out[12] = out[12].replace('| 87,812 | `3e1df9e` |', '| 88,516 | `f59ea1d` |')
    out[19] = out[19].replace('| 186,634 | `3e1df9e` |', '| 188,026 | `f59ea1d` |')
    out[20] = out[20].replace('| 21,827 | `3e1df9e` |', '| 21,806 | `f59ea1d` |')
    out[50] = out[50].replace('209,691 字节', '210,840 字节').replace('第 425 行', '第 427 行')
    out[51] = (out[51].replace('232,091 字节', '233,745 字节')
               .replace('表行二百七十六条', '表行二百七十八条')
               .replace('数据 153–425', '数据 153–427'))
    out[52] = out[52].replace('第 424 行', '第 426 行')
    out[54] = (out[54].replace('（180,034 字节）', '（%s 字节）' % format(s['pc'], ','))
               .replace('（89,825 字节）', '（%s 字节）' % format(s['sl'], ',')))
    out = out[:538] + [RM_BULLET.format(pc=format(s['pc'], ','), sl=format(s['sl'], ','))] + out[538:]
    return NL.join(out)


def edit_na(lines, s):
    assert lines[55].endswith(NA_TAIL_OLD), lines[55][-80:]
    assert lines[283].startswith('Round 429 索引与站点两笔'), lines[283][:40]
    out = lines[:]
    out[55] = out[55][:-len(NA_TAIL_OLD)] + NA_TAIL_NEW
    out = out[:284] + [NA_BULLET] + out[284:]
    return NL.join(out)


def edit_sa(lines, s):
    assert lines[93].startswith('| R429 | `3e1df9e` |'), lines[93]
    assert lines[94] == '', repr(lines[94])
    out = lines[:94] + [SA_ROW] + lines[94:]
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
    if dry:
        print('DRY：不落盘')
        return 0
    for k in ('rm', 'na', 'sa'):
        paths[k].write_text(out[k], encoding='utf-8')
    print('已落盘三份')
    return 0


if __name__ == '__main__':
    sys.exit(main())
