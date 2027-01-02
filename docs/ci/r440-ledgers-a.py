#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R440 台账A支：核对单新起 Round 439 章、短链总账换时点句与三页字节。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

FINAL = {'pc': 196395, 'sl': 92968, 'rm': 134770, 'na': 96035, 'sa': 9008}
PREV_TOTAL = 523899

IN = {
    'pc': (193114, '0469f6fa9e6423fa8fca78628ca10ab369df7d71'),
    'sl': (92340, 'c36145628136a2fce1ffdf65127c70928d135e2a'),
}
OUT = {
    'pc': (196395, '4cd944082e3e22336c921c9b9d7a15b8e74e43ea'),
    'sl': (92968, '541fc0d82e609166bc4e723a0349115247d78490'),
}

PC_P1 = ('索引两页 `0f4428c`（载荷 `5afd286`：`docs/ci/r439-index.py` 与 runner `.github/workflows/r439-index.yml` 同笔，'
         '`paths` 指 runner 自身路径）：`index-tail.md` 239,141 → 240,836（+1,695，322 → 324 行，'
         '接第 434、435 两行各 877 与 816 字节，加两个换行正好 1,695，表行二百八十一 → 二百八十三条、数据 153–435）；'
         '`rounds/README.md` 214,204 → 215,273（+1,069，543 → 545 行，两行各 553 与 523 字节、加两个换行 1,078，'
         '份数句「三百九十八份」换「四百份」少九字节，1,078 − 9 = 1,069）。')
PC_P2 = ('站点三页 `d1619a8`（载荷 `e1a5f0b`，runner `.github/workflows/r439-site.yml` 与载荷同笔）：'
         '`map.html` 192,502 → 193,939（第 433、434 两行 650 与 717 字节、两个换行共 1,369，'
         '`</table>` 随两行下移到第 612 行，表后句句首「第 432 行」→「第 434 行」等宽不占字节，'
         '链尾那句从 150 字节接到 218、净加 68：650＋717＋2＋68＝1,437）；'
         '`now.html` 21,796 → 21,765（四张卡进 438 与 437 两张 465 与 482，退掉 436 与 435 两张 465 与 510、'
         '合计 975，卡片净减 28；台账句「二十三万九千一百四十一」十一个字换「二十四万零八百三十六」十个字、'
         '少三字节，两笔合起来才是 −31）；'
         '`index.html` 90,669 → 91,368（`Latest` 续 R437 与 R438 两段共 699 字节，'
         '末行两处 `round-436` 与一处「第 436 轮」等长换到 438，字节不动）。')
PC_P3 = ('另记三处：索引与站点两支互不依赖，同轮并行推、各挂一支 runner，谁先落库都不影响另一支的常量；`map.html` 这一轮又涨 1,437 字节，与 R437 分毫不差——两笔补的两行恰好都是 650 与 717 字节，链尾也都各续 68，同一条算式 650＋717＋2＋68 走了一遍又一遍，于是「字节对上」在两笔之间完全不能互证，能证的只有 sha1 与 `diff`，本轮五份产物都另算了 sha1、逐份与本地稿比过；`now.html` 的 −31 不是「卡变短了」，而是 −28 的卡账与 −3 的中文数字账叠在一起，不拆开就会写错归因；份数句里的「到 Round 434」是表行号不是轮号（最新档案已是 `round-438.md`），这是 R429 起的老口径，照旧写、不新起第二套。')
PC_P4 = ('结构数照旧现量：`map.html` 的 `<tr><td>` 444 → 446（行首 320 → 322、六空格缩进 124 未变），'
         '「表已排到第」仍只一处、落点由第 611 行到第 613 行，`<table` 与 `</table>` 各 4 枚，'
         '末个 `</table>` 由第 610 行下移到第 612 行；'
         '`now.html` 卡片仍四张，序为 438–435，元素数 227 未变；'
         '`index.html` 元素数 328 未变；十六页的页面数与短链处数这一轮一枚没动，仍是 267 / 232 / 171。')
PC_P5 = ('十六页合计按现量相加：542,901 → 545,006（三页 304,967 → 307,072，净涨 2,105：'
         '`map.html` 1,437、`now.html` −31、`index.html` 699；其余十三页一字未动）。'
         '五份描述型台账随本笔一起到 {total} 字节（核对单 {pc}、短链总账 {sl}、阅读地图 {rm}、导航审计 {na}、对账页 {sa}），'
         '比上一笔的 523,899 长出 {diff} 字节；这一笔仍是短链与核对单同支先落、其余三份另一支随后，两轮之间的账才对得上。')

SL_ROW_MAP = '| `map.html` | 193,939 | 24 | 22 |'
SL_ROW_NOW = '| `now.html` | 21,765 | 26 | 24 |'
SL_ROW_IDX = '| `index.html` | 91,368 | 19 | 18 |'
SL_BULLET = ('- Round 439 索引与站点两笔先后落地后合到 545,006（索引 `0f4428c`、站点 `d1619a8`）：'
             '`map.html` 接上第 433、434 两行（650 与 717 字节）到 193,939，表后句句首推到「第 434 行」、'
             '链尾那句从 150 字节接到 218；'
             '`now.html` 四张卡进 438 与 437 两张（465 与 482），退掉 436 与 435 两张（465 与 510，合计 975），'
             '卡片净减 28、台账句中文数字少一字三字节、整页 −31 到 21,765；'
             '`index.html` 的 `Latest` 段续 R437 与 R438 两段共 699 字节到 91,368；'
             '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。')


def edit_pc(lines, s):
    total = sum(s.values())
    p5 = PC_P5.format(total=format(total, ','), pc=format(s['pc'], ','), sl=format(s['sl'], ','),
                      rm=format(s['rm'], ','), na=format(s['na'], ','), sa=format(s['sa'], ','),
                      diff=format(total - PREV_TOTAL, ','))
    new = ['### Round 439', '', PC_P1, '', PC_P2, '', PC_P3, '', PC_P4, '', p5]
    assert lines[1017].startswith('十六页合计按现量相加：540,793 → 542,901'), lines[1017][:40]
    assert lines[1007] == '### Round 437', lines[1007]
    assert lines[1018] == '', repr(lines[1018])
    assert lines[1019] == '', repr(lines[1019])
    return NL.join(lines[:1018] + [''] + new + lines[1018:])


def edit_sl(lines, s):
    assert lines[2].startswith('时点：Round 437（2027-01-02）。'), lines[2][:40]
    assert lines[2].count('542,901 字节') == 1, lines[2][-120:]
    assert lines[10] == '| `map.html` | 192,502 | 24 | 22 |', lines[10]
    assert lines[13] == '| `now.html` | 21,796 | 26 | 24 |', lines[13]
    assert lines[15] == '| `index.html` | 90,669 | 19 | 18 |', lines[15]
    assert lines[311].startswith('- Round 437 索引与站点两笔先后落地后合到 542,901'), lines[311][:40]
    assert lines[312] == '', repr(lines[312])
    out = lines[:]
    out[2] = out[2].replace('Round 437', 'Round 439').replace('542,901 字节', '545,006 字节')
    out[10] = SL_ROW_MAP
    out[13] = SL_ROW_NOW
    out[15] = SL_ROW_IDX
    return NL.join(out[:312] + [SL_BULLET] + out[312:])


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
        if OUT is not None:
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
