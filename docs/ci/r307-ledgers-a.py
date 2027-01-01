import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
dry = os.environ.get('DRY')

PC = """**同名文件在一页里出现两次时，改行、不数总数。** Round 307 的 `now.html` 里，`round-305.md` 在台账句与卡片各出现一次，`round-302.md` 只在卡片里一次。所以「删掉旧卡」那一步写成整行过滤——`keep = [l for l in L if d not in l]`，随后断言 `len(keep) == len(L) - 1`；比先 replace 再数全页 `count` 稳，后者会被台账句里的同名文件串到。插新卡也先按行定位再插在首卡之前，不靠全文顺序。这一轮五笔数据一条没红，靠的不是运气，是每条断言都落在「页面里本来有几处」上。

**连着几轮反向瘦身，先比两张卡，再看合计。** R305 的 `now.html` 短 33 字节、R306 短 38、R307 短 9。三张新卡都比被挤掉的那张短，是内容长短，不是页面掉了东西；判读的顺序是先比新旧两张卡的字节，再对三页合计——合计在长就说明只换了窗口里的内容。"""

SL_BULLET = """- Round 307 换数到 R307：`map.html` 接上第 306 行、表后句改到第 306 行并注明这一行是 R307 补的、到 89,968（长 956 字节）；`now.html` 的四张卡从 302–305 换到 303–306，台账句推到 `round-306.md` / 二百七十一份 / 一百五十七条 / 100,053 字节、到 21,798（短 9 字节——新卡比挤掉的 302 那行短）；`index.html` 的 `Latest` 补 R306 一段、末句改指 `round-306`、到 33,484；三页合计 381,561 → 383,184（+1,623）。短链仍二百六十七处，这一轮一张未增。"""

def fix(path, fn):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    t = fn(s)
    if dry:
        print(path, len(t.encode()))
        return None
    open(p, 'w', encoding='utf-8').write(t)
    return t

def pc(s):
    assert s.count('断言切片要够长，且「判据在下一行」不是处处适用') == 1
    assert s.endswith('\n')
    return s.rstrip('\n') + '\n\n' + PC + '\n'

def sl(s):
    a = '时点：Round 306（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 381,561 字节。'
    assert s.count(a) == 1
    s = s.replace(a, '时点：Round 307（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 383,184 字节。')
    for old, new in (
        ('| `map.html` | 89,012 | 24 | 22 |', '| `map.html` | 89,968 | 24 | 22 |'),
        ('| `now.html` | 21,807 | 26 | 24 |', '| `now.html` | 21,798 | 26 | 24 |'),
        ('| `index.html` | 32,808 | 19 | 18 |', '| `index.html` | 33,484 | 19 | 18 |'),
    ):
        assert s.count(old) == 1
        s = s.replace(old, new)
    b = '三页合计 380,072 → 381,561（+1,489）。短链仍二百六十七处，这一轮一张未增。'
    assert s.count(b) == 1
    assert s.endswith('\n')
    return s.rstrip('\n') + '\n' + SL_BULLET + '\n'

fix('docs/publish-checks.md', pc)
fix('docs/shortlink-inventory.md', sl)
if dry:
    sys.exit(0)
print('done')
