import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


CHECK_1 = (
    '**同一行里两处同名，先取最长的锚串一次换掉。** Round 308 改 `index.html` 的末句时，'
    '先换 `>round-306</a>。`、再去找 `round-306.md">round-306`，第二处锚串已被前一步改掉，'
    '`count` 归零——干跑直接停在那条断言上。改法是把两段合成一整串 '
    '`docs/rounds/round-306.md">round-306</a>。` 一次替换。同一行里两个字段都含同一个文件名时，'
    '顺序本身就是坑：要么一次换整串，要么换完前一处就按改后的字面重写后一处。'
)

CHECK_2 = (
    '**切片长度取锚串本身的长度。** R306 那次 `s[j + 1:j + 9]` 只有八字节，读回 `    </ta` '
    '与整串比必不等。R308 改成 `L[j + 1][:13].startswith("    </table>")`——切片取足锚串长度、'
    '再比前缀，十三是按 `    </table>` 十个字节加一点余量取的。凡是新写断言，先把锚串量一遍再写那个数。'
)

SL_HEAD_OLD = '时点：Round 307（2027-01-01）。'
SL_HEAD_NEW = '时点：Round 308（2027-01-01）。'

SL_MAP_OLD = '| `map.html` | 89,968 | 24 | 22 |'
SL_MAP_NEW = '| `map.html` | 90,877 | 24 | 22 |'
SL_NOW_OLD = '| `now.html` | 21,798 | 26 | 24 |'
SL_NOW_NEW = '| `now.html` | 21,807 | 26 | 24 |'
SL_IDX_OLD = '| `index.html` | 33,484 | 19 | 18 |'
SL_IDX_NEW = '| `index.html` | 34,038 | 19 | 18 |'

SL_TOT_OLD = '页面合计 383,184 字节。'
SL_TOT_NEW = '页面合计 384,656 字节。'

SL_BULLET = (
    '- Round 308 换数到 R308：`map.html` 接上第 307 行、表后句改到第 307 行并注明这一行是 R308 补的、'
    '到 90,877（长 909 字节）；`now.html` 的四张卡从 303–306 换到 304–307，台账句推到 `round-307.md` / '
    '二百七十二份 / 一百五十八条 / 101,341 字节、到 21,807（长 9 字节——新卡 485 字节、'
    '挤掉的 303 那行也 485，一进一出净零；长的九字节全在台账句里，新的字节数比旧的长三个字，'
    '连着三轮变短的势头就此反转）；`index.html` 的 `Latest` 补 R307 一段、末句改指 `round-307`、到 34,038；'
    '三页合计 383,184 → 384,656（+1,472）。短链仍二百六十七处，这一轮一张未增。'
)

# --- 核对单 ---
p = 'docs/publish-checks.md'
s = read(p)
assert s.count(CHECK_1) == 0
s = s.rstrip('\n') + '\n\n' + CHECK_1 + '\n\n' + CHECK_2 + '\n'
write(p, s)

# --- 短链总账 ---
p = 'docs/shortlink-inventory.md'
s = read(p)
assert s.count(SL_HEAD_OLD) == 1
s = s.replace(SL_HEAD_OLD, SL_HEAD_NEW)
assert s.count(SL_TOT_OLD) == 1
s = s.replace(SL_TOT_OLD, SL_TOT_NEW)
assert s.count(SL_MAP_OLD) == 1
s = s.replace(SL_MAP_OLD, SL_MAP_NEW)
assert s.count(SL_NOW_OLD) == 1
s = s.replace(SL_NOW_OLD, SL_NOW_NEW)
assert s.count(SL_IDX_OLD) == 1
s = s.replace(SL_IDX_OLD, SL_IDX_NEW)
assert s.count(SL_BULLET) == 0
s = s.rstrip('\n') + '\n' + SL_BULLET + '\n'
write(p, s)

for q in ('docs/publish-checks.md', 'docs/shortlink-inventory.md'):
    print(q, len(read(q).encode()))
if os.environ.get('DRY'):
    sys.exit(0)
