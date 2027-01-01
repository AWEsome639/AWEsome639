import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

BULLET = '- Round 304 换数到 R304：`map.html` 接上第 303 行、表后句改到第 303 行并注明这一行是 R304 补的、到 87,082（长 907 字节）；`now.html` 的四张卡从 299–302 换到 300–303，台账句推到 `round-303.md` / 二百六十八份 / 一百五十四条 / 95,947 字节、到 21,878（长 51 字节）；`index.html` 的 `Latest` 补 R303 一段、末句改指 `round-303`、到 31,683；三页合计 377,053 → 378,577（+1,524）。短链仍二百六十七处，这一轮一张未增。\n'

PARA = '\n**载荷的字节与本地不等，先 `cmp` 再挂 runner。** Round 304 推站点那支载荷，回执 `size` 报 4,613，本地文件却是 4,616——差的正是卡片里那枚全角空格，键入通道把它留成了半角，三字节变一字节。这一轮改法是别把全角空格直接打字进去，改用 Python 的 `\\u3000` 转义写，源码多三字节，交给解释器去生那一个字。推完先用 `git show FETCH_HEAD:<path> | cmp - <本地>` 比一遍，不等就订正，再挂 runner；三页正文本身两种写法等价，差的那三字节只在载荷里。\n\n**一句话里的数，也按落库后的实测再改一遍。** 表后句原先写「now 只长 45 字节」，那是写稿时的估数，真数 51；改法不是重推整支载荷，另写一支极小的补丁 `ci/r304-note.py`（401 字节），只换这一短句，与主载荷同在一支 runner 里连跑——补丁只碰一处，锚是一条唯一短句，红不了。\n'

# ---- shortlink-inventory.md ----
p = os.path.join(ROOT, 'docs/shortlink-inventory.md')
s = open(p, encoding='utf-8').read()
pairs = [
    ('时点：Round 303（2027-01-01）', '时点：Round 304（2027-01-01）'),
    ('页面合计 377,053 字节', '页面合计 378,577 字节'),
    ('| `map.html` | 86,175 | 24 | 22 |', '| `map.html` | 87,082 | 24 | 22 |'),
    ('| `now.html` | 21,827 | 26 | 24 |', '| `now.html` | 21,878 | 26 | 24 |'),
    ('| `index.html` | 31,117 | 19 | 18 |', '| `index.html` | 31,683 | 19 | 18 |'),
]
for a, b in pairs:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
s = s.rstrip('\n') + '\n' + BULLET
s = s.rstrip('\n') + '\n'

# ---- publish-checks.md ----
p2 = os.path.join(ROOT, 'docs/publish-checks.md')
t = open(p2, encoding='utf-8').read()
assert t.count('卡片列的两端也断言一次。') == 1, t.count('卡片列的两端也断言一次。')
t = t.rstrip('\n') + '\n' + PARA
t = t.rstrip('\n') + '\n'

print('shortlink', len(open(p, 'rb').read()), '->', len(s.encode()))
print('checks', len(open(p2, 'rb').read()), '->', len(t.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s)
open(p2, 'w', encoding='utf-8').write(t)
print('written')
