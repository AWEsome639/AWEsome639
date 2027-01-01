import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


RM = [
    ('2027-01-01 当轮（Round 307）的', '2027-01-01 当轮（Round 308）的'),
    ('| 首页 | `index.html` | 33,484 | `2838fe5` |', '| 首页 | `index.html` | 34,038 | `1339f48` |'),
    ('| Map | `map.html` | 89,968 | `2838fe5` |', '| Map | `map.html` | 90,877 | `1339f48` |'),
    ('| Now | `now.html` | 21,798 | `2838fe5` |', '| Now | `now.html` | 21,807 | `1339f48` |'),
    (
        '| 主索引 | 同仓 `docs/rounds/README.md` | 113,573 字节 | 一轮一行，表体止于第 306 行 |',
        '| 主索引 | 同仓 `docs/rounds/README.md` | 114,610 字节 | 一轮一行，表体止于第 307 行 |',
    ),
    (
        '| 补记 | 同仓 `docs/rounds/index-tail.md` | 100,053 字节，表行一百五十七条'
        '（含表头两行，数据 153–306，另有一行是第 225 行的归属订正） |',
        '| 补记 | 同仓 `docs/rounds/index-tail.md` | 101,341 字节，表行一百五十八条'
        '（含表头两行，数据 153–307，另有一行是第 225 行的归属订正） |',
    ),
]

RM_P1 = (
    'Round 308 碰到的是一处「顺序即坑」：`index.html` 的末句在同一行里有两处都含 '
    '`round-306.md`，先换了 `>round-306</a>。`、再去找 `round-306.md">round-306`，'
    '第二处锚串已被前一步改掉，`count` 归零——干跑停在那条断言上，一行没落。'
    '改法是把两段合成一整串一次替换；同一行里两个字段都写同一个文件名时，'
    '要么一次换整串，要么换完前一处就按改后的字面重写后一处。'
)

RM_P2 = (
    '切片那条也从「够长」落成了数：`map.html` 插行前断言锚的下一行是 `</table>`，'
    '这次写成 `L[j + 1][:13].startswith("    </table>")`，十三按锚串十个字节加一点余量取；'
    'R306 那次只切八字节，读回 `    </ta`，与整串比必不等。'
)

RM_P3 = (
    '四份描述型台账这一轮收口到 384,656：核对单 42,924 → 43,815、短链总账 35,115 → 35,826'
    '（`2cff7ce`）、本页与导航审计随之换数。'
)

NAV = [
    ('| `index.html` | 33,484 | 16 | — |', '| `index.html` | 34,038 | 16 | — |'),
    ('| `now.html` | 21,798 | 11 | — （首页写作 `./`） |', '| `now.html` | 21,807 | 11 | — （首页写作 `./`） |'),
    ('| `map.html` | 89,968 | 12 |', '| `map.html` | 90,877 | 12 |'),
    ('R307 补第 306 行） |', 'R307 补第 306 行，R308 补第 307 行） |'),
    ('R307 复算 383,184。', 'R307 复算 383,184，R308 复算 384,656。'),
]

NAV_BULLET = (
    '- R308（2027-01-01）：`map.html` 轮次表接上第 307 行、到 90,877（长 909 字节），'
    '`now.html` 的四张卡从 303–306 换到 304–307、到 21,807（长 9 字节——新卡 485 字节、'
    '挤掉的 303 那行也 485，一进一出净零，长的九字节全在台账句里，'
    '台账句同时换到 `round-307.md` / 二百七十二份 / 一百五十八条 / 101,341 字节、第 307 行），'
    '`index.html` 的 `Latest` 补 R307 一段、到 34,038；三页合计 383,184 → 384,656（+1,472）。'
    '本表十六行的字节跟着换，nav 条数一处未动。'
)

# --- 阅读地图 ---
p = 'docs/reading-map.md'
s = read(p)
for old, new in RM:
    assert s.count(old) == 1, old[:40]
    s = s.replace(old, new)
s = s.rstrip('\n') + '\n\n' + RM_P1 + '\n\n' + RM_P2 + '\n\n' + RM_P3 + '\n'
write(p, s)

# --- 导航审计 ---
p = 'docs/site-nav-audit.md'
s = read(p)
for old, new in NAV:
    assert s.count(old) == 1, old[:40]
    s = s.replace(old, new)
s = s.rstrip('\n') + '\n' + NAV_BULLET + '\n'
write(p, s)

for q in ('docs/reading-map.md', 'docs/site-nav-audit.md'):
    print(q, len(read(q).encode()))
if os.environ.get('DRY'):
    sys.exit(0)
