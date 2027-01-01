import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---- 1. publish-checks.md ----
P = ROOT / 'docs/publish-checks.md'
s = P.read_text()
assert s.count('十六页合计按现量相加：475,250 → 476,438。') == 0
assert s.rstrip('\n').endswith('十六页合计按现量相加：473,966 → 475,250。')

SEC = """### Round 367

索引两页 `801043d`（载荷 `2f5a118` 3,640、runner `2610636` 557）：补记页 173,520 → 174,923（第 363 行 1,402 字节、连换行 1,403；表行二百一十 → 二百一十一条），主索引 177,624 → 178,221（表体第 363 行 596 字节、份数句到「Round 36 到 Round 362，共三百二十八份」）。

站点三页 `0df2e3e`（载荷 `072b54b` 5,054、runner `ebbf0f6` 526）：`map.html` 148,259 → 149,165（第 363 行 837 字节、连换行 838，两段表后句各续 34 字节并一起推到 363 与 362），`now.html` 21,884 → 21,785（新卡 498 换掉 `round-360` 那张 606，四卡 366–363，台账句 400 → 409，净短 99），`index.html` 67,173 → 67,554（`Latest` 段 49,550 → 49,931，续 R366 一段 381 字节）。三页合计 237,316 → 238,504。

结构数照旧现量：`map.html` 行首 `<tr><td>` 250 → 251，`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 366–363；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：475,250 → 476,438。

"""

before = len(s.encode())
s = s.rstrip('\n') + '\n\n' + SEC
P.write_text(s)
after = len(s.encode())
print('publish-checks', before, '->', after)

# ---- 2. shortlink-inventory.md ----
Q = ROOT / 'docs/shortlink-inventory.md'
t = Q.read_text()
L = t.split('\n')
assert L[2].startswith('时点：Round 366（2027-01-02）。')
assert t.count('页面合计 475,250 字节') == 1
assert L[10] == '| `map.html` | 148,259 | 24 | 22 |'
assert L[13] == '| `now.html` | 21,884 | 26 | 24 |'
assert L[15] == '| `index.html` | 67,173 | 19 | 18 |'
assert L[-1] == '' and L[-2] == ''

L[2] = L[2].replace('Round 366（2027-01-02）', 'Round 367（2027-01-02）')
L[2] = L[2].replace('页面合计 475,250 字节', '页面合计 476,438 字节')
L[10] = '| `map.html` | 149,165 | 24 | 22 |'
L[13] = '| `now.html` | 21,785 | 26 | 24 |'
L[15] = '| `index.html` | 67,554 | 19 | 18 |'

TAIL = ('Round 367 三页一笔落地后合到 476,438（`0df2e3e`）：`map.html` 接上第 363 行（837 字节、连换行 838，两段表后句各续 34 并一起推到 363 与 362）到 149,165；'
        '`now.html` 新卡 498 换掉 `round-360` 那张 606，四卡 366–363，台账句 400 → 409，到 21,785；`index.html` 的 `Latest` 续 R366 一段 381 字节，到 67,554。'
        '三页 237,316 → 238,504。图床短链这一轮无增减，仍二百六十七处、逐页相加二百三十二、去重一百七十一个；页面里的外链皆为三十天签名票据，到期需替换。')

before = len(t.encode())
t = '\n'.join(L[:-2]).rstrip('\n') + '\n\n' + TAIL + '\n\n'
Q.write_text(t)
after = len(t.encode())
print('shortlink-inventory', before, '->', after)
assert t.count('476,438') == 2, t.count('476,438')
assert t.count('475,250') == 2, t.count('475,250')

if os.environ.get('DRY'):
    sys.exit(0)
