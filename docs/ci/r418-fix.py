import hashlib
import os
import sys

NA = 'docs/site-nav-audit.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_NA = 86709

na = open(NA, encoding='utf-8').read()
assert len(na.encode()) == 86710, len(na.encode())

N = na.split('\n')
assert len(N) == 276, len(N)
assert N[268].startswith('Round 413 索引与站点两笔'), N[268][:30]
assert N[269] == '', repr(N[269][:20])
assert N[270].startswith('Round 417 索引与站点两笔'), N[270][:30]
assert N[271] == '' and N[272] == '', (len(N[271]), len(N[272]))
assert N[273].startswith('Round 415 索引与站点两笔'), N[273][:30]
assert N[274] == '' and N[275] == ''

TAIL415 = N[273]
TAIL417 = N[270]
N = N[:270] + [TAIL415, '', TAIL417, '', ''] + N[276:]
na_new = '\n'.join(N)

print('na %d -> %d %+d' % (len(na.encode()), len(na_new.encode()), len(na_new.encode()) - len(na.encode())))
print('lines %d -> %d' % (len(N), len(N)))
if DRY:
    print('sha1 na', hashlib.sha1(na_new.encode()).hexdigest()[:10])
    sys.exit(0)

assert len(na_new.encode()) == EXPECT_NA, len(na_new.encode())
open(NA, 'w', encoding='utf-8').write(na_new)
print('written')
