import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

SEG = 'Round 305 又验了一遍，这一回错在「数」的来路上：补记页要接第 304 行，载荷里按「行号减 149」自己推了一遍，写成「一百五十三 → 一百五十四条」，可真值就写在上一轮 `now.html` 的台账句里——一百五十四条，加一行即一百五十五条。往后取这种数，先去页面里读已有的那个（`now.html` 的台账句、本页的台账表），不要从公式再推一遍；推出来的与量出来的差一位，三与四、四与五各三字节，改前改后字节全等，`ls-tree` 看不出来，只有 `git show` 读字才见。补丁是 `docs/ci/r305-note.py`，666 字节，只换那一处括号。 四份描述型台账这一轮一并收口到 380,072：核对单 40,405 → 41,167、短链总账 33,371 → 33,953（`e8bcf86`）、导航审计 26,643 → 27,119。'

BULLET = '- R305（2027-01-01）：`map.html` 轮次表接上第 304 行、到 88,076（长 994 字节），`now.html` 的四张卡换到 301–304、到 21,845（这回短 33 字节——新卡比挤掉的 300 那行短，台账句同时换到 `round-304.md` / 二百六十九份 / 一百五十五条 / 97,276 字节、第 304 行），`index.html` 的 `Latest` 补 R304 一段、到 32,217；三页合计 378,577 → 380,072（+1,495）。'


def row(lines, anchor, a, b):
    idx = [i for i, l in enumerate(lines) if l.startswith(anchor)]
    assert len(idx) == 1, (anchor, len(idx))
    i = idx[0]
    assert lines[i].count(a) == 1, (anchor, a, lines[i].count(a))
    lines[i] = lines[i].replace(a, b)
    return lines


def rep(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)


# reading-map
p = os.path.join(ROOT, 'docs/reading-map.md')
s = open(p, encoding='utf-8').read()
s2 = rep(s, '当轮（Round 304）', '当轮（Round 305）')
L = s2.split('\n')
L = row(L, '| 首页 | `index.html` | 31,683 | `5d896f4` |', '31,683 | `5d896f4`', '32,217 | `5db4f3f`')
L = row(L, '| Map | `map.html` | 87,082 | `5d896f4` |', '87,082 | `5d896f4`', '88,076 | `5db4f3f`')
L = row(L, '| Now | `now.html` | 21,878 | `5d896f4` |', '21,878 | `5d896f4`', '21,845 | `5db4f3f`')
L = row(L, '| 主索引 | 同仓 `docs/rounds/README.md` |', '109,994 字节 | 一轮一行，表体止于第 303 行', '111,106 字节 | 一轮一行，表体止于第 304 行')
L = row(L, '| 补记 | 同仓 `docs/rounds/index-tail.md` |', '95,947 字节，表行一百五十四条（含表头两行，数据 153–303', '97,276 字节，表行一百五十五条（含表头两行，数据 153–304')
s2 = '\n'.join(L).rstrip('\n') + '\n\n' + SEG + '\n'

# site-nav-audit
p2 = os.path.join(ROOT, 'docs/site-nav-audit.md')
t = open(p2, encoding='utf-8').read()
t2 = rep(t, '| `index.html` | 31,683 | 16 | — |', '| `index.html` | 32,217 | 16 | — |')
t2 = rep(t2, '| `map.html` | 87,082 | 12 |', '| `map.html` | 88,076 | 12 |')
t2 = rep(t2, '| `now.html` | 21,878 | 11 | — （首页写作 `./`） |', '| `now.html` | 21,845 | 11 | — （首页写作 `./`） |')
t2 = rep(t2, '，R303 补第 302 行，R304 补第 303 行', '，R303 补第 302 行，R304 补第 303 行，R305 补第 304 行')
t2 = rep(t2, 'R304 复算 378,577。', 'R304 复算 378,577，R305 复算 380,072。')
t2 = t2.rstrip('\n') + '\n' + BULLET + '\n'

if os.environ.get('DRY'):
    print('reading-map', len(s.encode()), '->', len(s2.encode()))
    print('nav-audit', len(t.encode()), '->', len(t2.encode()))
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s2)
open(p2, 'w', encoding='utf-8').write(t2)
print('done')
