import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


P_A = 'docs/publish-checks.md'
P_B = 'docs/shortlink-inventory.md'

s = read(P_A)
assert s.count('**切片长度取锚串本身的长度。**') == 1
add = '\n\n'.join([
    '**先删后数，数的是另一件事。** Round 309 的站点载荷里，删掉旧卡（`round-304.md` 那一行）之后才去数卡片——`len(first) == 4` 必红，剩下的只有三张。删与数是两步：断言要么站在删前、要么站在删后，写成四等于将「删之前」的账记在「删之后」。凡改动里带删，先想清楚那条断言站在哪一侧。',
    '**同一行两处含同一个短句，链式一次改完再验。** `map.html` 表后句一行里 `表已排到第 307 行` 与 `第 307 行是 Round 308 补的` 都含 `第 307 行`，先换前一处、后一处也随之挪；这一轮改成在同一行上连做两次 `replace`、再对终值断言，比「改一处数一处」稳。',
])
s_new = s.rstrip('\n') + '\n\n' + add + '\n'

t = read(P_B)
L = t.split('\n')
old_t = '时点：Round 308（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 384,656 字节。'
assert L[2] == old_t, repr(L[2])
L[2] = '时点：Round 309（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 386,204 字节。'

for oldrow, newrow in [
    ('| `map.html` | 90,877 | 24 | 22 |', '| `map.html` | 91,843 | 24 | 22 |'),
    ('| `now.html` | 21,807 | 26 | 24 |', '| `now.html` | 21,823 | 26 | 24 |'),
    ('| `index.html` | 34,038 | 19 | 18 |', '| `index.html` | 34,604 | 19 | 18 |'),
]:
    hit = [i for i, l in enumerate(L) if l == oldrow]
    assert len(hit) == 1, (oldrow, hit)
    L[hit[0]] = newrow

bullet = '- Round 309 换数到 R309：`map.html` 接上第 308 行、表后句改到第 308 行并注明这一行是 R309 补的、到 91,843（长 966 字节）；`now.html` 的四张卡从 304–307 换到 305–308，台账句推到 `round-308.md` / 二百七十三份 / 一百五十九条 / 102,720 字节、到 21,823（长 16 字节——新卡比挤掉的 304 那行略长，另有一截来自台账句里字节数与行号各多一字）；`index.html` 的 `Latest` 补 R308 一段、末句改指 `round-308`、到 34,604；三页合计 384,656 → 386,204（+1,548）。短链仍二百六十七处，这一轮一张未增。'
tail = [i for i, l in enumerate(L) if l.startswith('- Round 308 换数到 R308')]
assert len(tail) == 1, tail
L.insert(tail[0] + 1, bullet)
t_new = '\n'.join(L)

print('publish-checks', len(s.encode()), '->', len(s_new.encode()))
print('shortlink', len(t.encode()), '->', len(t_new.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

write(P_A, s_new)
write(P_B, t_new)
