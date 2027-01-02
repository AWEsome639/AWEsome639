from pathlib import Path
import hashlib, sys
NL = chr(10)
ROOT = Path(__file__).resolve().parents[2]
FINAL = {'pc': 205041, 'sli': 94989, 'rm': 136512, 'sna': 97817, 'sa': 9227}
TOTAL = 543586
PREV_TOTAL = 538766
DIFF = 4820
IN = {'docs/publish-checks.md': (202133, 'be5c23374c11'), 'docs/shortlink-inventory.md': (94334, '2d93b9d9e9de')}
OUT = {'docs/publish-checks.md': 205041, 'docs/shortlink-inventory.md': 94989}

def num(n):
    return format(n, ',')

def load(rel):
    p = ROOT / rel
    b = p.read_bytes()
    size, sha = IN[rel]
    got = hashlib.sha1(b).hexdigest()[:12]
    if len(b) != size or got != sha:
        print('IN mismatch', rel, len(b), got)
        sys.exit(1)
    return b.decode()

def put(rel, text):
    b = text.encode()
    if len(b) != OUT[rel]:
        print('OUT mismatch', rel, len(b), 'expected', OUT[rel])
        sys.exit(1)
    (ROOT / rel).write_bytes(b)
    print('wrote', rel, len(b))

def build_pc(text):
    a = text.split(NL)
    p1 = '索引两页 `1336f12`（载荷 `0329ab4`：`docs/ci/r445-index.py` 与 runner `.github/workflows/r445-index.yml` 同笔，`paths` 指 runner 自身路径）：`docs/rounds/index-tail.md` 244,281 → 245,991（+1,710，328 → 330 元素，接第 440、441 两行各 877 与 831 字节、两枚换行共 2 字节）；`docs/rounds/README.md` 217,424 → 218,535（+1,111，表体补 571 与 538 两行、两枚换行 2 字节，份数句那行 40,689 一字未涨，「共四百零四份」等宽换「共四百零六份」）。'
    p2 = '站点三页 `57ecf5a`（载荷 `b615316`，runner `.github/workflows/r445-site.yml` 与载荷同笔）：`map.html` 196,802 → 198,237（第 439、440 两行 679 与 686 字节、两枚换行 2 字节，表后句与链尾那一行 6,078 → 6,146 净涨 68，四者相加 1,435）；`now.html` 21,768 → 21,800，净涨 32：四张卡进 444 与 443 两张（465 与 514），退掉 441 与 440 两张（482 与 465），这一回进的不比退的全，净差 32 全落在卡片上，台账句那五个数全等宽、整句一字节未动；`index.html` 92,766 → 93,497（+731，`Latest` 段那一行 75,143 → 75,874，尾部「第 442 轮」那行等宽换 444）。'
    p3 = '另记三处：一是 `map.html` 里 `</table>` 共有四处（0-based 101、118、172 与末处），只有末处那一个是四空格缩进，插行的断言得「下标＋字面」双卡，否则可能落到前两张表后面；二是这一章里有两个数不是本笔产物——`now.html` 的台账句要报补记页的字节与行号（245,991 与第 441 行），那是索引笔算出来的，两仓虽互不阻塞，数字却有先后，只能先在本地把索引载荷跑出终值、回写进站点载荷再推；三是「四卡净 0」并不是规律——444 那张与退掉的 440 那张同为 465 字节，443 那张 514 比 439 的 482 长 32，净差就这样全落在卡片上。'
    p4 = '结构数照旧现量：`map.html` 的 `<tr><td>` 450 → 452（行首 326 → 328、六空格缩进 124 未变），「表已排到第」仍只一处、落点由第 617 行到第 619 行，`<table` 与 `</table>` 各 4 枚，末个 `</table>` 由第 616 行下移到第 618 行；`now.html` 卡片仍四张，序为 444–441，元素数 227 未变；`index.html` 元素数 328 未变；十六页的页面数与短链处数这一轮一枚没动，仍是 267 / 232 / 171。'
    p5 = ('十六页合计按现量相加：549,270 → 551,468（三页 311,336 → 313,468，净涨 2,198：`map.html` 1,435、`now.html` 32、`index.html` 731；其余十三页一字未动）。五份描述型台账随本笔一起到 '
          + num(TOTAL) + ' 字节（核对单 ' + num(FINAL['pc']) + '、短链总账 ' + num(FINAL['sli']) + '、阅读地图 ' + num(FINAL['rm']) + '、导航审计 ' + num(FINAL['sna']) + '、对账页 ' + num(FINAL['sa']) + '），比上一笔的 ' + num(PREV_TOTAL) + ' 长出 ' + num(DIFF) + ' 字节；这一笔仍是短链与核对单同支先落、其余三份另一支随后，两轮之间的账才对得上。')
    if not a[1053].startswith('十六页合计按现量相加：547,133 → 549,270') or a[1054] != '':
        print('pc anchor mismatch', a[1053][:30])
        sys.exit(1)
    block = ['', '### Round 445', '', p1, '', p2, '', p3, '', p4, '', p5, '']
    return NL.join(a[:1054] + block + a[1055:])

def build_sli(text):
    a = text.split(NL)
    if not a[2].startswith('时点：Round 443（2027-01-02）。') or '页面合计 549,270 字节' not in a[2]:
        print('sli head mismatch', a[2][:40])
        sys.exit(1)
    a[2] = a[2].replace('Round 443（2027-01-02）', 'Round 445（2027-01-02）').replace('页面合计 549,270 字节', '页面合计 551,468 字节')
    b = ('- Round 445 索引与站点两笔先后落地后合到 551,468（索引 `1336f12`、站点 `57ecf5a`）：`map.html` 接上第 439、440 两行（679 与 686 字节）到 198,237，表后句句首推到「第 440 行」、链尾多续 68 字节，那一行整行 6,078 → 6,146；`now.html` 四张卡进 444 与 443 两张（465 与 514）又退掉 441 与 440 两张（482 与 465），进的不比退的全，卡片净涨 32、台账句等宽，整页 +32 到 21,800；`index.html` 的 `Latest` 段一行 75,143 长到 75,874，尾部那一行等宽换 444，整页 +731 到 93,497；十六页合计 549,270 → 551,468，三页 311,336 → 313,468。')
    if not a[314].startswith('- Round 443 索引与站点两笔先后落地后合到 549,270') or a[315] != '':
        print('sli tail mismatch', a[314][:30])
        sys.exit(1)
    return NL.join(a[:315] + [b] + a[315:])

put('docs/publish-checks.md', build_pc(load('docs/publish-checks.md')))
put('docs/shortlink-inventory.md', build_sli(load('docs/shortlink-inventory.md')))
print('A done')
