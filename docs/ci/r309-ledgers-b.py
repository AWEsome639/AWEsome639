import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


# ---- reading-map.md
p = 'docs/reading-map.md'
s = read(p)
L = s.split('\n')
assert '（Round 308）' in L[4]
L[4] = L[4].replace('（Round 308）', '（Round 309）')
for oldrow, newrow in [
    ('| 首页 | `index.html` | 34,038 | `1339f48` |', '| 首页 | `index.html` | 34,604 | `cc60375` |'),
    ('| Map | `map.html` | 90,877 | `1339f48` |', '| Map | `map.html` | 91,843 | `cc60375` |'),
    ('| Now | `now.html` | 21,807 | `1339f48` |', '| Now | `now.html` | 21,823 | `cc60375` |'),
]:
    hit = [i for i, l in enumerate(L) if l.startswith(oldrow)]
    assert len(hit) == 1, (oldrow, hit)
    L[hit[0]] = L[hit[0]].replace(oldrow, newrow)
hit = [i for i, l in enumerate(L) if l.startswith('| 主索引 |')]
assert len(hit) == 1, hit
L[hit[0]] = '| 主索引 | 同仓 `docs/rounds/README.md` | 115,673 字节 | 一轮一行，表体止于第 308 行 |'
hit = [i for i, l in enumerate(L) if l.startswith('| 补记 |')]
assert len(hit) == 1, hit
L[hit[0]] = '| 补记 | 同仓 `docs/rounds/index-tail.md` | 102,720 字节，表行一百五十九条（含表头两行，数据 153–308，另有一行是第 225 行的归属订正） | 第 153 轮起先记在这，一行一轮，等主索引整篇重推时并入 |'
while L and L[-1] == '':
    L.pop()
L += [
    '',
    'Round 309 碰到的是一处「删与数是两步」：站点载荷里先删掉 `round-304.md` 那一行、再去数卡片，`len(first) == 4` 必红——剩下的只有三张，四这张账记的是删之前。断言要么站在删前、要么站在删后，写清楚才好过。',
    '',
    '另一处是同一行两处含同一个短句：`map.html` 表后句里 `表已排到第 307 行` 与 `第 307 行是 Round 308 补的` 都含 `第 307 行`，这一轮改成在同一行上连做两次 `replace`、再对终值断言。',
    '',
    '四份描述型台账这一轮收口到 386,204：核对单 43,815 → 44,545、短链总账 35,826 → 36,451（`c737c6d`）、本页与导航审计随之换数。',
]
s_new = '\n'.join(L) + '\n'

# ---- site-nav-audit.md
q = 'docs/site-nav-audit.md'
t = read(q)
M = t.split('\n')
for oldrow, newrow in [
    ('| `index.html` | 34,038 | 16 | — |', '| `index.html` | 34,604 | 16 | — |'),
    ('| `now.html` | 21,807 | 11 | — （首页写作 `./`） |', '| `now.html` | 21,823 | 11 | — （首页写作 `./`） |'),
]:
    hit = [i for i, l in enumerate(M) if l == oldrow]
    assert len(hit) == 1, (oldrow, hit)
    M[hit[0]] = newrow
hit = [i for i, l in enumerate(M) if l.startswith('| `map.html` | 90,877 | 12 |')]
assert len(hit) == 1, hit
k = hit[0]
assert M[k].count('R308 补第 307 行） |') == 1
M[k] = M[k].replace('| `map.html` | 90,877 | 12 |', '| `map.html` | 91,843 | 12 |').replace('R308 补第 307 行） |', 'R308 补第 307 行，R309 补第 308 行） |')
hit = [i for i, l in enumerate(M) if l.startswith('- 这一页的字节也记真数：')]
assert len(hit) == 1, hit
k = hit[0]
assert M[k].endswith('R308 复算 384,656。')
M[k] = M[k] + 'R309 复算 386,204。'
assert M[k].count('R309 复算 386,204。') == 1
hit = [i for i, l in enumerate(M) if l.startswith('- R308（2027-01-01）：')]
assert len(hit) == 1, hit
M.insert(hit[0] + 1, '- R309（2027-01-01）：`map.html` 轮次表接上第 308 行、到 91,843（长 966 字节），`now.html` 的四张卡从 304–307 换到 305–308、到 21,823（长 16 字节——新卡比挤掉的 304 那行略长，另有一截来自台账句里字节数与行号各多一字，台账句同时换到 `round-308.md` / 二百七十三份 / 一百五十九条 / 102,720 字节、第 308 行），`index.html` 的 `Latest` 补 R308 一段、到 34,604；三页合计 384,656 → 386,204（+1,548）。本表十六行的字节跟着换，nav 条数一处未动。')
t_new = '\n'.join(M)

print('reading-map', len(s.encode()), '->', len(s_new.encode()))
print('nav-audit', len(t.encode()), '->', len(t_new.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

write(p, s_new)
write(q, t_new)
