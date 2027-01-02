from pathlib import Path
import hashlib, sys
NL = chr(10)
ROOT = Path(__file__).resolve().parents[2]
FINAL = {'pc': 202133, 'sli': 94334, 'rm': 135929, 'sna': 97216, 'sa': 9154}
IN = {'docs/reading-map.md': (135353, 'ffaaf98892a2'), 'docs/site-nav-audit.md': (96623, '7449df4ec6e3'), 'docs/rounds/sums-audit.md': (9081, '04f86c2a75f3')}
OUT = {'docs/reading-map.md': 135929, 'docs/site-nav-audit.md': 97216, 'docs/rounds/sums-audit.md': 9154}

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

def build_rm(text):
    a = text.split(NL)
    if not a[4].startswith('表里的字节数是 2027-01-02 当轮（Round 441）'):
        print('rm head mismatch', a[4][:30])
        sys.exit(1)
    a[4] = a[4].replace('（Round 441）', '（Round 443）')
    if '| 92,067 | `c85f8be` |' not in a[12] or '| 195,367 | `c85f8be` |' not in a[19] or '| 21,765 | `c85f8be` |' not in a[20]:
        print('rm page rows mismatch')
        sys.exit(1)
    a[12] = a[12].replace('| 92,067 | `c85f8be` |', '| 92,766 | `c4a194b` |')
    a[19] = a[19].replace('| 195,367 | `c85f8be` |', '| 196,802 | `c4a194b` |')
    a[20] = a[20].replace('| 21,765 | `c85f8be` |', '| 21,768 | `c4a194b` |')
    if '216,348 字节' not in a[50] or '表体止于第 437 行' not in a[50]:
        print('rm main row mismatch')
        sys.exit(1)
    a[50] = a[50].replace('216,348 字节', '217,424 字节').replace('表体止于第 437 行', '表体止于第 439 行')
    if '242,594 字节，表行二百八十八条（含表头两行，数据 153–437' not in a[51]:
        print('rm tail row mismatch')
        sys.exit(1)
    a[51] = a[51].replace('242,594 字节，表行二百八十八条（含表头两行，数据 153–437', '244,281 字节，表行二百九十条（含表头两行，数据 153–439')
    if '表体止于第 436 行' not in a[52]:
        print('rm order row mismatch')
        sys.exit(1)
    a[52] = a[52].replace('表体止于第 436 行', '表体止于第 438 行')
    if '`docs/publish-checks.md`（199,212 字节）' not in a[54] or '`docs/shortlink-inventory.md`（93,648 字节）' not in a[54]:
        print('rm outside row mismatch')
        sys.exit(1)
    a[54] = a[54].replace('（199,212 字节）', '（' + num(FINAL['pc']) + ' 字节）').replace('（93,648 字节）', '（' + num(FINAL['sli']) + ' 字节）')
    b = ('Round 443 索引与站点各一笔（索引 `cdde548`、站点 `c4a194b`）：补记页 242,594 → 244,281、主索引 216,348 → 217,424，表体止于第 439 行、表行二百九十条，份数句到四百零四份；站点三页到 196,802 / 21,768 / 92,766，`map.html` 表后句推到「第 438 行」并续链尾 68 字节，`now.html` 四卡换 442–439、整页只涨三字节；十六页 549,270（三页 311,336）。这一笔同时将五份描述型台账推到 R443 截面，其中核对单到 ' + num(FINAL['pc']) + '、短链总账到 ' + num(FINAL['sli']) + '，另三份随本页同笔换值。')
    if not a[543].startswith('Round 441 索引与站点各一笔') or a[544] != '':
        print('rm tail mismatch', a[543][:30])
        sys.exit(1)
    return NL.join(a[:544] + [b] + a[544:])

def build_sna(text):
    a = text.split(NL)
    tail = 'R441 复算 547,133（三页净涨 2,127：`map.html` 1,428、`now.html` 0、`index.html` 699）。'
    if not a[55].endswith(tail):
        print('sna sum sentence mismatch', a[55][-40:])
        sys.exit(1)
    a[55] = a[55] + 'R443 复算 549,270（三页净涨 2,137：`map.html` 1,435、`now.html` 3、`index.html` 699）。'
    b = ('Round 443 索引与站点两笔（索引 `cdde548`、站点 `c4a194b`）：`map.html` 接上第 437、438 两行（647 与 718 字节）到 196,802，`</table>` 随两行下移到第 616 行，表后句句首推到「第 438 行」，链尾续 68 字节；`now.html` 四张卡进 442 与 441 两张、退 440 与 439 两张，两两同宽，整页只涨三字节到 21,768；`index.html` 的 `Latest` 段续 R441 与 R442 两段共 699 字节到 92,766；十六页合计 547,133 → 549,270。')
    if not a[289].startswith('Round 441 索引与站点两笔（索引 `de7a442`') or a[290] != '':
        print('sna tail mismatch', a[289][:30])
        sys.exit(1)
    return NL.join(a[:290] + [b] + a[290:])

def build_sa(text):
    a = text.split(NL)
    row = '| R443 | `c4a194b` | 92,766 | 196,802 | 21,768 | 549,270 | 549,270 | 0 |'
    if not a[99].startswith('| R441 | `c85f8be` |') or a[100] != '':
        print('sa table mismatch', a[99][:30])
        sys.exit(1)
    return NL.join(a[:100] + [row] + a[100:])

put('docs/reading-map.md', build_rm(load('docs/reading-map.md')))
put('docs/site-nav-audit.md', build_sna(load('docs/site-nav-audit.md')))
put('docs/rounds/sums-audit.md', build_sa(load('docs/rounds/sums-audit.md')))
print('B done')
