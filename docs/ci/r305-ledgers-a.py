import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

PARA = '**表行数不是自己再推一遍，而是上一轮页面里已经写下的那个数。** Round 305 加第 304 行，先在载荷里按「行号减 149」推成「一百五十三 → 一百五十四条」，真值却是上一轮 `now.html` 台账句里写着的「一百五十四条」，加一行即一百五十五条。改法不是重推整支载荷，另写一支 666 字节的补丁 `docs/ci/r305-note.py`，`count == 1` 断言一条括号里的短句，只换那一处。这一笔值得记的还有一层：`index-tail.md` 改前改后都是 97,276 字节——三与四、四与五各三字节，字节全等，`git ls-tree -l` 看不出来，得 `git show FETCH_HEAD:<path> | grep` 读字才见。字节相等不等于没改，也不等于改对了。'

BULLET = '- Round 305 换数到 R305：`map.html` 接上第 304 行、表后句改到第 304 行并注明这一行是 R305 补的、到 88,076（长 994 字节）；`now.html` 的四张卡从 300–303 换到 301–304，台账句推到 `round-304.md` / 二百六十九份 / 一百五十五条 / 97,276 字节、到 21,845（短 33 字节——新卡比挤掉的 300 那行短，去重后反而瘦了）；`index.html` 的 `Latest` 补 R304 一段、末句改指 `round-304`、到 32,217；三页合计 378,577 → 380,072（+1,495）。短链仍二百六十七处，这一轮一张未增。'


def rep(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)


# publish-checks
p = os.path.join(ROOT, 'docs/publish-checks.md')
s = open(p, encoding='utf-8').read()
s2 = s.rstrip('\n') + '\n\n' + PARA + '\n'
assert s2.endswith('\n') and not s2.endswith('\n\n')

# shortlink-inventory
p2 = os.path.join(ROOT, 'docs/shortlink-inventory.md')
t = open(p2, encoding='utf-8').read()
t2 = rep(t, '时点：Round 304（2027-01-01）。', '时点：Round 305（2027-01-01）。')
t2 = rep(t2, '页面合计 378,577 字节。', '页面合计 380,072 字节。')
t2 = rep(t2, '| `map.html` | 87,082 | 24 | 22 |', '| `map.html` | 88,076 | 24 | 22 |')
t2 = rep(t2, '| `now.html` | 21,878 | 26 | 24 |', '| `now.html` | 21,845 | 26 | 24 |')
t2 = rep(t2, '| `index.html` | 31,683 | 19 | 18 |', '| `index.html` | 32,217 | 19 | 18 |')
t2 = t2.rstrip('\n') + '\n' + BULLET + '\n'

if os.environ.get('DRY'):
    print('publish-checks', len(s.encode()), '->', len(s2.encode()))
    print('shortlink', len(t.encode()), '->', len(t2.encode()))
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s2)
open(p2, 'w', encoding='utf-8').write(t2)
print('done')
