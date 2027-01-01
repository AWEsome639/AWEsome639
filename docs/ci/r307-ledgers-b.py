import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
dry = os.environ.get('DRY')

TAIL = """Round 307 换的是「改行」的位置：`now.html` 里 `round-305.md` 在台账句与卡片各出现一次、`round-302.md` 只在卡片里一次，所以删旧卡写成整行过滤并断言恰少一行，插新卡先按行定位、插在首卡之前，再回改台账句——两处同名都改到，一处不多。三页里 map 长 956 字节、index 长 676、now 又短 9（新卡比挤掉的那张短，连着三轮反向瘦身，合计仍在长）。

四份描述型台账这一轮收口到 383,184：核对单 41,967 → 42,924、短链总账 34,557 → 35,115（`5f7beba`）、本页与导航审计随之换数。"""

AUDIT = """- R307（2027-01-01）：`map.html` 轮次表接上第 306 行、到 89,968（长 956 字节），`now.html` 的四张卡从 302–305 换到 303–306、到 21,798（这回短 9 字节——新卡比挤掉的 302 那行短，台账句同时换到 `round-306.md` / 二百七十一份 / 一百五十七条 / 100,053 字节、第 306 行），`index.html` 的 `Latest` 补 R306 一段、到 33,484；三页合计 381,561 → 383,184（+1,623）。本表十六行的字节跟着换，nav 条数一处未动。"""

def fix(path, fn):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    t = fn(s)
    if dry:
        print(path, len(t.encode()))
        return None
    open(p, 'w', encoding='utf-8').write(t)
    return t

def rep1(s, old, new):
    assert s.count(old) == 1, old[:40]
    return s.replace(old, new)

def rm(s):
    s = rep1(s, '当轮（Round 306）的 `wc -c` 实测值',
             '当轮（Round 307）的 `wc -c` 实测值')
    s = rep1(s, '| 首页 | `index.html` | 32,808 | `0aab5ae` |',
             '| 首页 | `index.html` | 33,484 | `2838fe5` |')
    s = rep1(s, '| Map | `map.html` | 89,012 | `0aab5ae` |',
             '| Map | `map.html` | 89,968 | `2838fe5` |')
    s = rep1(s, '| Now | `now.html` | 21,807 | `0aab5ae` |',
             '| Now | `now.html` | 21,798 | `2838fe5` |')
    s = rep1(s, '112,287 字节 | 一轮一行，表体止于第 305 行',
             '113,573 字节 | 一轮一行，表体止于第 306 行')
    s = rep1(s, '98,618 字节，表行一百五十六条（含表头两行，数据 153–305',
             '100,053 字节，表行一百五十七条（含表头两行，数据 153–306')
    a = '四份描述型台账这一轮一并收口到 381,561：核对单 41,167 → 41,967、短链总账 33,953 → 34,557（`51f0433`）、本页与导航审计随之换数。'
    s = rep1(s, a, a + '\n\n' + TAIL)
    return s

def au(s):
    s = rep1(s, '| `index.html` | 32,808 | 16 | — |',
             '| `index.html` | 33,484 | 16 | — |')
    s = rep1(s, '| `now.html` | 21,807 | 11 | — （首页写作 `./`） |',
             '| `now.html` | 21,798 | 11 | — （首页写作 `./`） |')
    s = rep1(s, 'R306 补第 305 行） |', 'R306 补第 305 行，R307 补第 306 行） |')
    s = rep1(s, '| `map.html` | 89,012 | 12 |', '| `map.html` | 89,968 | 12 |')
    s = rep1(s, 'R305 复算 380,072，R306 复算 381,561。',
             'R305 复算 380,072，R306 复算 381,561，R307 复算 383,184。')
    assert s.endswith('\n')
    return s.rstrip('\n') + '\n' + AUDIT + '\n'

fix('docs/reading-map.md', rm)
fix('docs/site-nav-audit.md', au)
if dry:
    sys.exit(0)
print('done')
