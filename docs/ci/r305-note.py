import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

p = os.path.join(ROOT, 'docs/rounds/index-tail.md')
s = open(p, encoding='utf-8').read()
A = '（补记页表行一百五十三 → 一百五十四条、主索引份数句推到 Round 303 / 二百六十八份）'
B = '（补记页表行一百五十四 → 一百五十五条、主索引份数句推到 Round 303 / 二百六十八份）'
assert s.count(A) == 1, s.count(A)
s2 = s.replace(A, B)

if os.environ.get('DRY'):
    print('index-tail', len(s.encode()), '->', len(s2.encode()))
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s2)
print('done')
