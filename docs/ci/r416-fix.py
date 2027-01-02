import hashlib
import os
import sys

P = 'docs/rounds/round-415.md'
DRY = os.environ.get('DRY') == '1'
EXPECT = 4668

s = open(P, encoding='utf-8').read()
assert len(s.encode()) == 4266, len(s.encode())
A = '四卡换 415–412'
B = '站点笔写的 415–412 与 R413、R414 两段'
assert s.count(A) == 1, s.count(A)
assert s.count(B) == 1, s.count(B)

s = s.replace(A, '四卡换 414–411').replace(B, '站点笔写的 414–411 与 R413、R414 两段')

APP = (
    '\n'
    '订正（Round 416）：上面写的「四卡换 415–412」其实是 414–411 —— `now.html` 的站点笔每次只进两张最新档案、退两张最旧，'
    '这一笔进的是 414 与 413（530 与 495 字节），退的是 410 与 409（434 与 516），`Latest` 同理只续到 R414。'
    '这两句在 R416 台账笔核对现量时才看出来，原样记在此处，不改上一段的其余数。\n'
)
s = s + APP

print('415 %d -> %d %+d' % (4266, len(s.encode()), len(s.encode()) - 4266))
if DRY:
    print('sha1', hashlib.sha1(s.encode()).hexdigest()[:10])
    sys.exit(0)

assert len(s.encode()) == EXPECT, len(s.encode())
open(P, 'w', encoding='utf-8').write(s)
print('written')
