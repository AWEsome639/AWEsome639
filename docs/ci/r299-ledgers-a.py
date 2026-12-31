import io

PUB = 'docs/publish-checks.md'
SL = 'docs/shortlink-inventory.md'

PARAS = '''这一轮又碰到同一件事的两面，记下来当往后每轮的固定动作。

先是「新写的句子，干跑照样准」。上一轮将干跑分成两种情形，说完「改过句子只作逻辑校验」，容易让人以为新写的话也要落地才算数。可这一轮的站点三页全是新句子，干跑量到 82,655 / 21,864 / 29,174，落地再量（`git cat-file -s FETCH_HEAD:<page>`）仍是这三个数，一个字节都没走样。干跑准不准，看的不是句子新旧，而是「跑完之后有没人再动那份稿」；载荷自己写完就提交、提交完就推送，中间没人插手，量到的就是落地量。真正会让干跑失准的只有一种情形：写完稿又手工改了正文，或者预估一个数写进载荷、而没有让载荷自己长出来。

再是「跨仓的字节要等前一仓落地」。`now.html` 的台账句里写着补记页的字节与行数，这一轮是 89,031 与一百四十九行；这两个数只有主页仓那笔索引提交落地之后才存在。次序于是不能换：索引两页先落，量出 89,031 与 105,421，再去写站点三页；站点落了，量出 82,655 / 21,864 / 29,174，最后才编四份台账。这一串里任何一环提前，都会写进一个当时并不存在的数。

还有一处要留意 `now.html` 的走向。连着两轮，换四张卡之后页都变短：上一轮删的第 293 张比新补的第 297 张长，短 115 字节；这一轮删的第 294 张又比新补的第 298 张长，短 88 字节。这不是异常，是卡片长短本就随那一轮改动多少而变；台账照实记负数，也别为了「页该长」去添字。
'''

SL_BULLET = '- Round 299 换数到 R299 截面：`map.html` 接上第 298 行、表后句改到第 298 行并注明这一行是 R299 补的、到 82,655（长 818 字节）；`now.html` 的四张卡从 294–297 换到 295–298，台账句推到 `round-298.md` / 二百六十三份 / 一百四十九行 / 89,031 字节、到 21,864（短 88 字节，删去的那张卡比新卡长）；`index.html` 的 `Latest` 补 R298 一段、末句改指 `round-298`、到 29,174（长 394 字节）；三页合计 370,503 → 371,627（+1,124），短链一处未增，仍是二百六十七处、逐页相加 232、去重 171。'


def rd(p):
    return io.open(p, encoding='utf-8').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


import subprocess

s = rd(PUB)
assert s.endswith('\n')
assert s.count('页也不必逐轮变长。') == 1
s = s.rstrip('\n') + '\n\n' + PARAS
wr(PUB, s)
print('publish-checks', len(s.encode('utf-8')), repr(s[-1]))

s = rd(SL)
old_time = '时点：Round 298（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 370,503 字节。'
assert s.count(old_time) == 1
s = s.replace(old_time, '时点：Round 299（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 371,627 字节。')

for old, new in [
    ('| `map.html` | 81,837 | 24 | 22 |', '| `map.html` | 82,655 | 24 | 22 |'),
    ('| `now.html` | 21,952 | 26 | 24 |', '| `now.html` | 21,864 | 26 | 24 |'),
    ('| `index.html` | 28,780 | 19 | 18 |', '| `index.html` | 29,174 | 19 | 18 |'),
]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)

assert s.count('| `map.html` | 82,655 | 24 | 22 |') == 1
assert s.count('| `now.html` | 21,864 | 26 | 24 |') == 1
assert s.count('| `index.html` | 29,174 | 19 | 18 |') == 1
assert s.count('三页合计 369,319 → 370,503（+1,184）') == 1

s = s.rstrip('\n') + '\n' + SL_BULLET + '\n'
wr(SL, s)
print('shortlink', len(s.encode('utf-8')))

subprocess.check_call(['git', 'add', PUB, SL])
subprocess.check_call(['git', 'commit', '-q', '-m', 'docs: ledgers A to round 299'])
subprocess.check_call(['git', 'push', '-q', 'origin', 'HEAD:main'])
print('pushed')
