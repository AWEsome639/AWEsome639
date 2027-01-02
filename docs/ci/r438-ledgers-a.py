#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R438 台账A支：核对单新起 Round 437 章、短链总账换时点句与三页字节。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

FINAL = {'pc': 193114, 'sl': 92340, 'rm': 134176, 'na': 95334, 'sa': 8935}
PREV_TOTAL = 518745

IN = {
    'pc': (189981, '19580dd334ea6d0cfe4b642dcf0b86308b5dd8db'),
    'sl': (91707, 'f1f5bd82f7a21e3b7d7ffcba2e0d2bfde03fd231'),
}
OUT = {
    'pc': (193114, '0469f6fa9e6423fa8fca78628ca10ab369df7d71'),
    'sl': (92340, 'c36145628136a2fce1ffdf65127c70928d135e2a'),
}

PC_P1 = ('索引两页 `477a379`（载荷 `9483661`：`docs/ci/r437-index.py` 与 runner `.github/workflows/r437-index.yml` 同笔，'
         '`paths` 指 runner 自身路径）：`index-tail.md` 237,450 → 239,141（+1,691，320 → 322 行，'
         '接第 432、433 两行各 873 与 816 字节，加两个换行正好 1,691，表行二百八十一 → 二百八十三条、数据 153–433）；'
         '`rounds/README.md` 213,132 → 214,204（+1,072，541 → 543 行，两行各 547 与 523 字节，'
         '份数句等长换成「到 Round 432，共三百九十八份」，不占字节）。')
PC_P2 = ('站点三页 `2e7524d`（载荷 `990a423`，runner `.github/workflows/r437-site.yml` 与载荷同笔）：'
         '`map.html` 191,065 → 192,502（第 431、432 两行 650 与 717 字节＋两个换行，`</table>` 随两行下移到第 610 行，'
         '表后句句首「第 430 行」→「第 432 行」等宽不占字节，链尾那句从 82 字节接到 150、净加 68：650＋717＋2＋68＝1,437）；'
         '`now.html` 21,824 → 21,796（四张卡进 436 与 435 两张 465 与 482，退掉 434 与 433 两张 465 与 510、合计 975，'
         '卡片净减 28；台账句两处中文数字一减一加正好抵平，另两处等宽，整页 −28）；'
         '`index.html` 89,970 → 90,669（`Latest` 续 R435 与 R436 两段共 699 字节，'
         '末行两处 `round-434` 与一处「第 434 轮」等长换到 436，字节不动）。')
PC_P3 = ('另记三处：这一笔仍是索引与站点各一笔、末者建档，故两仓同一轮落地；中文数字不是「差不多长」——'
         '「三百九十九」换「四百零一」少一位、减三字节，「二十三万七千四百五十」换「二十三万九千一百四十一」多一位、加三字节，'
         '两句合起来才恰好抵平，光看一句去估 `now.html` 的终值会差三字节，凡涉及中文数字的等宽假设都要先 '
         '`len(s.encode())` 逐段算；锚句换数字倒是等宽的——「第 430 行」→「第 432 行」一分不动，'
         '`map.html` 那 +1,437 全落在链尾 68 与两行 1,369 上，增量得按段算、不能按句算；'
         '`</table>` 也不能拿 `count` 定位，全文四枚，插入前先打印下标确认末个在 610，插两行后又下移，下一笔还得重打印。')
PC_P4 = ('结构数照旧现量：`map.html` 的 `<tr><td>` 442 → 444（行首 318 → 320、六空格缩进 124 未变），'
         '「表已排到第」仍只一处、落点由第 609 行到第 611 行，`<table` 与 `</table>` 各 4 枚，'
         '末个 `</table>` 由第 608 行下移到第 610 行；'
         '`now.html` 卡片仍四张，序为 436–433；十六页的页面数与短链处数这一轮一枚没动，仍是 267 / 232 / 171。')
PC_P5 = ('十六页合计按现量相加：540,793 → 542,901（三页 302,859 → 304,967，净涨 2,108：'
         '`map.html` 1,437、`now.html` −28、`index.html` 699；其余十三页一字未动）。'
         '五份描述型台账随本笔一起到 {total} 字节（核对单 {pc}、短链总账 {sl}、阅读地图 {rm}、导航审计 {na}、对账页 {sa}），'
         '比上一笔的 518,745 长出 {diff} 字节；这一笔仍是短链与核对单同支先落、其余三份另一支随后，两轮之间的账才对得上。')

SL_ROW_MAP = '| `map.html` | 192,502 | 24 | 22 |'
SL_ROW_NOW = '| `now.html` | 21,796 | 26 | 24 |'
SL_ROW_IDX = '| `index.html` | 90,669 | 19 | 18 |'
SL_BULLET = ('- Round 437 索引与站点两笔先后落地后合到 542,901（索引 `477a379`、站点 `2e7524d`）：'
             '`map.html` 接上第 431、432 两行（650 与 717 字节）到 192,502，表后句句首推到「第 432 行」、'
             '链尾那句从 82 字节接到 150；'
             '`now.html` 四张卡进 436 与 435 两张（465 与 482），退掉 434 与 433 两张（465 与 510，合计 975），'
             '卡片净减 28、台账句两处中文数字一减一加抵平、整页 −28 到 21,796；'
             '`index.html` 的 `Latest` 段续 R435 与 R436 两段共 699 字节到 90,669；'
             '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。')


def edit_pc(lines, s):
    total = sum(s.values())
    p5 = PC_P5.format(total=format(total, ','), pc=format(s['pc'], ','), sl=format(s['sl'], ','),
                      rm=format(s['rm'], ','), na=format(s['na'], ','), sa=format(s['sa'], ','),
                      diff=format(total - PREV_TOTAL, ','))
    new = ['### Round 437', '', PC_P1, '', PC_P2, '', PC_P3, '', PC_P4, '', p5]
    assert lines[1005].startswith('十六页合计按现量相加：538,570 → 540,793'), lines[1005][:40]
    assert lines[995] == '### Round 435', lines[995]
    assert lines[1006] == '', repr(lines[1006])
    assert lines[1007] == '', repr(lines[1007])
    return NL.join(lines[:1006] + [''] + new + lines[1006:])


def edit_sl(lines, s):
    assert lines[2].startswith('时点：Round 435（2027-01-02）。'), lines[2][:40]
    assert lines[2].count('540,793 字节') == 1, lines[2][-120:]
    assert lines[10] == '| `map.html` | 191,065 | 24 | 22 |', lines[10]
    assert lines[13] == '| `now.html` | 21,824 | 26 | 24 |', lines[13]
    assert lines[15] == '| `index.html` | 89,970 | 19 | 18 |', lines[15]
    assert lines[310].startswith('- Round 435 索引与站点两笔先后落地后合到 540,793'), lines[310][:40]
    out = lines[:]
    out[2] = out[2].replace('Round 435', 'Round 437').replace('540,793 字节', '542,901 字节')
    out[10] = SL_ROW_MAP
    out[13] = SL_ROW_NOW
    out[15] = SL_ROW_IDX
    return NL.join(out[:311] + [SL_BULLET] + out[311:])


def main() -> int:
    dry = os.environ.get('DRY') == '1'
    raw = {}
    for key in ('pc', 'sl'):
        b = {'pc': PC, 'sl': SL}[key].read_bytes()
        raw[key] = b
        print('改前 %s：%d 字节 %s' % (key, len(b), hashlib.sha1(b).hexdigest()))
        assert (len(b), hashlib.sha1(b).hexdigest()) == IN[key], (key, len(b), hashlib.sha1(b).hexdigest())
    out = {
        'pc': edit_pc(raw['pc'].decode().split(NL), FINAL),
        'sl': edit_sl(raw['sl'].decode().split(NL), FINAL),
    }
    for k in ('pc', 'sl'):
        b = out[k].encode()
        print('终值 %s：%d 字节 %s' % (k, len(b), hashlib.sha1(b).hexdigest()))
        assert (len(b), hashlib.sha1(b).hexdigest()) == OUT[k], (k, len(b), hashlib.sha1(b).hexdigest())
        assert b.endswith(NL.encode()), k
    if dry:
        print('DRY：不落盘')
        return 0
    PC.write_text(out['pc'], encoding='utf-8')
    SL.write_text(out['sl'], encoding='utf-8')
    print('已落盘两份')
    return 0


if __name__ == '__main__':
    sys.exit(main())
