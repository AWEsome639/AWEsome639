import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
if os.environ.get('DRY'):
    print('dry ok')
    sys.exit(0)

CHK = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

c = CHK.read_text(encoding='utf-8')
assert c.count('Round 322。一轮里出现两个') == 1
assert c.rstrip().endswith('台账只记落定的那一次。')
ADD = (
    'Round 323。一支载荷在本机带着三段分区注释，推上去时省了这三段，`diff` 报三处差异，'
    '逐行看全是注释行 —— 行为一字不差。备份比对先看差异是不是注释，别一看见红就重推；'
    '注释行少了，后面每一段的上下文行号都会跟着挪，`diff` 的 hunk 头一并错位，更要用它看内容、不用它数行。\n\n'
    '断言里的切片宽度也要量着写。这一轮判四张卡的顺序，先写 `x[42:51]` 切出空串，'
    '改成按 `rounds/` 切开再取前十位，仍把档案名后面那个点算进去，连红两次才落到九位。'
    '凡是「取前几位」的判据，先拿一行现成的串试一刀，看切出来是什么，再写进断言。\n\n'
    '插卡的位置取的是「第一张卡的下标」，插完再求和；若先算好四张的号、插完再拿来删，'
    '那几个下标全会往后错一位。这一轮先插、再按 href 全串找回被挤掉的那一张，两件事各走一遍。\n'
)
new_c = c.rstrip('\n') + '\n\n' + ADD
CHK.write_text(new_c, encoding='utf-8')

s = SL.read_text(encoding='utf-8')
assert s.count('时点：Round 322（2027-01-01）') == 1
assert s.count('页面合计 406,327 字节') == 1
s = s.replace('时点：Round 322（2027-01-01）', '时点：Round 323（2027-01-01）', 1)
s = s.replace('页面合计 406,327 字节', '页面合计 407,913 字节', 1)

for old, new in (
    ('| `map.html` | 105,579 | 24 | 22 |', '| `map.html` | 106,476 | 24 | 22 |'),
    ('| `now.html` | 21,785 | 26 | 24 |', '| `now.html` | 21,801 | 26 | 24 |'),
    ('| `index.html` | 40,963 | 19 | 18 |', '| `index.html` | 41,636 | 19 | 18 |'),
):
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

BUL = (
    '- Round 323 换数到 R323：`map.html` 接上第 322 行（新行 828 字节）、'
    '两段「表已排到第 N 行」各添一句（上一段改到第 322 行并续「第 322 行是 Round 323 补的」、'
    '下一段改到第 321 行并续「第 321 行是 Round 322 补的」，各 34 字节），'
    '到 106,476（长 897 字节）；`now.html` 的四张卡从 317–320 换到 318–321，'
    '新卡 477 字节、挤掉的 318 那行 464，台账句里「一百七十一条→一百七十三条」'
    '与「十二万一千四百零二→十二万二千七百七十七」合起来多三字节，相抵净长 16 字节，到 21,801；'
    '`index.html` 的 `Latest` 补 R322 一段、末句改指 `round-322`、到 41,636（长 673）。'
    '三页合计 406,327 → 407,913（+1,586）。短链仍二百六十七处，这一轮一张未增。\n'
)
assert s.rstrip('\n').endswith('三页合计 404,914 → 406,327（+1,413）。短链仍二百六十七处，这一轮一张未增。')
s = s.rstrip('\n') + '\n' + BUL
assert s.count('- Round 323 换数到 R323') == 1
SL.write_text(s, encoding='utf-8')

print('chk', len(new_c.encode()), 'sl', len(s.encode()))
