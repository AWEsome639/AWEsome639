#!/usr/bin/env python3
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SI = ROOT / 'docs/shortlink-inventory.md'

pc = PC.read_text(encoding='utf-8')
assert pc.endswith('\n')
assert pc.count('干跑打印不当字节账') == 1

PARA = (
    '**开合标签也数一遍。** 这一轮要往 `map.html` 第六节那张长表的表尾插行，顺手数了一下：`<table` 四处、'
    '`</table>` 只三处 —— 排了三百一十八行的这张表一直没有闭合标签，浏览器自己兜住了，页面上看不出半点异样。'
    '这一轮在末行之后补了一行 `</table>`。凡「在表尾插行」的活，先数开合标签；开合不等的地方，新行其实落在'
    '一个没有立足点的结构里，今天兜得住，换个渲染器就未必。\n\n'
    '**同句出现两处，只改一处就是新的陈旧数。** `map.html` 里有两段几乎一样的「表已排到第 N 行」说明，'
    '第二段一直差着一轮 —— 前几十轮只按位置改了上面那一段，下面那段便以一轮的差挂在公开页上。'
    '判断「这段改过没有」要按句子内容找齐所有同句，别只按位置取第一个；同页两段近乎重复，说明它们当初就是'
    '一次复制留下的，改的时候要么一起改，要么干脆只留一段（留哪段也算排版决定，别默认第一个）。\n\n'
    '**断言里的 pristine 计数先量。** `index.html` 那一支头一版写 「档案名至少出现两次」，实跑才知青值是 1 ——'
    '全页只有末行这一处写着档案名。这与 R316 那条「一律写旧值加 k」是同一件事，只是这次又栽在「看着应该有两处」'
    '的直觉上。写断言前先 `grep -c` 现量，凡是估出来的数，一次也别放过。\n'
)
new_pc = pc.rstrip('\n') + '\n\n' + PARA
assert new_pc.count('开合标签也数一遍') == 1

si = SI.read_text(encoding='utf-8')
assert si.count('时点：Round 318（2027-01-01）') == 1
assert si.count('页面合计 400,278 字节') == 1
si = si.replace('时点：Round 318（2027-01-01）', '时点：Round 319（2027-01-01）')
si = si.replace('页面合计 400,278 字节', '页面合计 401,730 字节')

for old, new in [
    ('| `map.html` | 101,779 | 24 | 22 |', '| `map.html` | 102,731 | 24 | 22 |'),
    ('| `now.html` | 21,860 | 26 | 24 |', '| `now.html` | 21,811 | 26 | 24 |'),
    ('| `index.html` | 38,705 | 19 | 18 |', '| `index.html` | 39,254 | 19 | 18 |'),
]:
    assert si.count(old) == 1, old
    si = si.replace(old, new)

BUL = (
    '- Round 319 换数到 R319：`map.html` 接上第 318 行（新行 870 字节）、'
    '两段「表已排到第 N 行」各添一句（上一段到第 318 行、下一段到第 317 行，各 34 字节）、'
    '顺带补上这张长表一直缺的 `</table>`（一行 14 字节），到 102,731（长 952 字节）；'
    '`now.html` 的四张卡从 313–316 换到 314–317，新卡 464 字节、挤掉的 314 那行 513，短 49；'
    '台账句里「二百八十二→二百八十三」「一百六十八→一百六十九」「十一万五千四百三十九→十一万六千九百五十三」'
    '「第 317→318」四处字数未变，净零；全页短 49 字节。`index.html` 的 `Latest` 补 R318 一段、'
    '末句改指 `round-318`、到 39,254（长 549）。三页合计 400,278 → 401,730（+1,452）。'
    '短链仍二百六十七处，这一轮一张未增。\n'
)
si = si.rstrip('\n') + '\n' + BUL
assert si.count('- Round 319 换数到 R319') == 1

print('publish-checks', len(pc.encode()), '->', len(new_pc.encode()))
print('shortlink-inventory', len(si.encode()) - len(BUL.encode()) - 0, '->', len(si.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(new_pc, encoding='utf-8')
SI.write_text(si, encoding='utf-8')
print('written')
