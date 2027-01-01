import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs' / 'publish-checks.md'
S = ROOT / 'docs' / 'shortlink-inventory.md'

P1 = (
    '**回执与本地不等，先 diff 认字，再判是不是编码事故。** Round 311 的站点载荷回执 4,923、'
    '本机 `wc -c` 4,928，差五字节。上一轮同样差三字节，那是全角空格被留成半角；'
    '这一轮 `diff` 下来只一处：本机写的是 `[... if 条件].__len__() == 1`，'
    '远端那条是 `len([...]) == 1`，两写法等价，只是多五字节。'
    '写法上尽量朴素——能写 `len([...])` 就别写 `.__len__()`，差出来的字节才只剩真正的事故。'
)

P2 = (
    '**全角空格交给变量承载。** 上一轮那枚 U+3000 是直接敲进卡片文案的。Round 311 改成在载荷顶部写 '
    '`SB = \'\\u3000\'`，卡片用 `\'<b>Round 310</b>\' + SB + \'…\'` 拼——'
    '三处定稿文案里一次也没有直接敲出来的全角空格，回执也就不必逐处核对。'
    '凡以后还要在 `<b>Round N</b>` 后留一个全角隔断，都从变量取。'
)

BUL = (
    '- Round 311 换数到 R311：`map.html` 接上第 310 行、表后句改到第 310 行并注明这一行是 R311 补的、'
    '到 93,653（长 891 字节）；`now.html` 的四张卡从 306–309 换到 307–310，'
    '新卡 485 字节、挤掉的 306 那行 473，台账句 400 → 406，两下一共长 18；'
    '`index.html` 的 `Latest` 补 R310 一段、末句改指 `round-310`、到 35,652（长 560）。'
    '三页合计 387,620 → 389,089（+1,469）。短链仍二百六十七处，这一轮一张未增。'
)

p = P.read_text(encoding='utf-8')
assert p.count('表是升序的，末行的下一行是空行。') == 1
p2 = p.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'

s = S.read_text(encoding='utf-8')
assert s.count('时点：Round 310（2027-01-01）') == 1
s = s.replace('时点：Round 310（2027-01-01）', '时点：Round 311（2027-01-01）')
assert s.count('页面合计 387,620 字节') == 1
s = s.replace('页面合计 387,620 字节', '页面合计 389,089 字节')

for old, new in [
    ('| `map.html` | 92,762 | 24 | 22 |', '| `map.html` | 93,653 | 24 | 22 |'),
    ('| `now.html` | 21,832 | 26 | 24 |', '| `now.html` | 21,850 | 26 | 24 |'),
    ('| `index.html` | 35,092 | 19 | 18 |', '| `index.html` | 35,652 | 19 | 18 |'),
]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)

s2 = s.rstrip('\n') + '\n' + BUL + '\n'

print('checks', len(p2.encode('utf-8')), 'short', len(s2.encode('utf-8')))

if os.environ.get('DRY'):
    print('dry ok')
    sys.exit(0)

P.write_text(p2, encoding='utf-8')
S.write_text(s2, encoding='utf-8')
print('written')
