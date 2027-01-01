#!/usr/bin/env python3
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

rm = RM.read_text(encoding='utf-8')
assert rm.count('当轮（Round 318）') == 1
rm = rm.replace('当轮（Round 318）', '当轮（Round 319）')

for old, new in [
    ('| 首页 | `index.html` | 38,705 | `12652b0` |', '| 首页 | `index.html` | 39,254 | `38399b3` |'),
    ('| Map | `map.html` | 101,779 | `12652b0` |', '| Map | `map.html` | 102,731 | `38399b3` |'),
    ('| Now | `now.html` | 21,860 | `12652b0` |', '| Now | `now.html` | 21,811 | `38399b3` |'),
    ('125,895 字节', '126,930 字节'),
    ('115,439 字节，表行一百六十八条（含表头两行，数据 153–317', '116,953 字节，表行一百六十九条（含表头两行，数据 153–318'),
]:
    assert rm.count(old) == 1, old
    rm = rm.replace(old, new)

assert rm.count('表体止于第 317 行') == 2
rm = rm.replace('表体止于第 317 行', '表体止于第 318 行')

TAIL = (
    '\n四份描述型台账这一轮收口到 401,730：核对单 52,352 → 53,821、短链总账 41,744 → 42,593（`1a47560`）、'
    '本页与导航审计随之换数。这一轮在 `map.html` 那张长表的末行之后补了一行 `</table>` —— 页内四处开、三处合，'
    '排了三百一十八行的这张表一直没有闭合过。\n\n'
    '索引两页也在这一轮接上第 318 行：补记页 115,439 → 116,953、主索引 125,895 → 126,930（`cd49ace`）；'
    '站点三页 101,779 → 102,731 / 21,860 → 21,811 / 38,705 → 39,254（`38399b3`），十六页合计停在 401,730。'
    '两条新行写的都是 R318 那一轮的账：五笔数据、两仓、四张台账加一份建档。\n'
)
new_rm = rm.rstrip('\n') + '\n' + TAIL
assert new_rm.count('401,730') >= 2

na = NA.read_text(encoding='utf-8')
for old, new in [
    ('| `index.html` | 38,705 | 16 | — |', '| `index.html` | 39,254 | 16 | — |'),
    ('| `map.html` | 101,779 | 12 | —', '| `map.html` | 102,731 | 12 | —'),
    ('| `now.html` | 21,860 | 11 | —', '| `now.html` | 21,811 | 11 | —'),
    ('R318 补第 317 行）', 'R318 补第 317 行，R319 补第 318 行）'),
    ('R318 复算 400,278。', 'R318 复算 400,278。R319 复算 401,730。'),
]:
    assert na.count(old) == 1, old
    na = na.replace(old, new)

BUL = (
    '- R319（2027-01-01）：`map.html` 轮次表接上第 318 行、到 102,731（新行 870 字节），'
    '顺手补上这张表一直缺的 `</table>`（一行 14 字节），两段「表已排到第 N 行」各添一句 ——'
    '上一段到第 318 行、下一段到第 317 行；`now.html` 四卡换 314–317、新卡 464 换掉 314 那行 513、'
    '台账句换到 `round-318.md` / 二百八十三份 / 一百六十九条 / 116,953 字节 / 第 318 行、到 21,811；'
    '`index.html` 的 `Latest` 补 R318 一段、到 39,254、末句改指 `round-318`，三页合计 400,278 → 401,730。'
    '这一轮核到一个结构缺口：开合标签数不等，插行之前先把它们数一遍。\n'
)
new_na = na.rstrip('\n') + '\n' + BUL
assert new_na.count('- R319（2027-01-01）') == 1
assert new_na.endswith('\n')

print('reading-map', len(rm.encode()), '->', len(new_rm.encode()))
print('site-nav-audit', len(na.encode()), '->', len(new_na.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(new_rm, encoding='utf-8')
NA.write_text(new_na, encoding='utf-8')
print('written')
