import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

# ---------- publish-checks.md ----------
s = PC.read_text(encoding='utf-8')
assert s.count('### Round 364') == 1, s.count('### Round 364')
assert s.count('十六页合计按现量相加：472,816 → 473,966。') == 1
assert s.count('### Round 365') == 0
assert s.count('### Round 366') == 0

SEG_PC = (
    '### Round 365\n'
    '\n'
    '台账三样补齐到 Round 364 现量，一支 runner 收五文件（载荷 `605111f` 与 `3784789`、runner `6422669`、数据笔 `bbaaebe`）：'
    '本页接上 `### Round 363` 与 `### Round 364` 两段，从 110,463 到 112,202；短链总账 68,352 → 69,034、阅读地图 110,802 → 111,390、'
    '导航审计 64,677 → 65,360、对账页 6,088 → 6,161，五笔落库值与干跑全等。站点三页这一轮未动，仍 147,429 / 21,967 / 66,636'
    '（三页 236,032、十六页 473,966）。另订正 `round-364.md` 三处估数（`7b9cac4`，3,394 → 3,885）：`map.html` 第 361 行真值 683 字节'
    '（连换行 684，原先估 487）、`now.html` 新卡 520 换掉 486（原先估 635）、台账句 403 → 406；教训是表行与卡片尺寸要 `git diff -U0` 量行，'
    '不能从全页增量反推。\n'
    '\n'
    '### Round 366\n'
    '\n'
    '索引两页 `323fb9d`（载荷 `ab002f2`，因一个字形重推 `7689502`、runner `69b0f7a`）：补记页 172,263 → 173,520'
    '（第 362 行 1,256 字节、连换行 1,257；表行二百零九 → 二百一十条），主索引 177,128 → 177,624'
    '（表体第 362 行 495 字节、份数句到「Round 36 到 Round 361，共三百二十七份」）。\n'
    '\n'
    '站点三页 `62cdcd4`（载荷 `c0aa92d`、runner `88c0eaa`）：`map.html` 147,429 → 148,259（第 362 行 761 字节、连换行 762，'
    '两段表后句各续 34 字节并一起推到 362 与 361），`now.html` 21,967 → 21,884（新卡 508 与 385 两张换掉 `round-359`、`round-358` 两张，'
    '四卡 365–360，台账句净短 6），`index.html` 66,636 → 67,173（`Latest` 段 49,013 → 49,550，续 R364 与 R365 两段）。'
    '三页合计 236,032 → 237,316。\n'
    '\n'
    '结构数照旧现量：`map.html` 行首 `<tr><td>` 249 → 250，`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，'
    '序为 365–360；十六页的页面数与短链处数这一轮一个没动。\n'
    '\n'
    '十六页合计按现量相加：473,966 → 475,250。\n'
)
PC.write_text(s.rstrip('\n') + '\n\n' + SEG_PC, encoding='utf-8')

# ---------- shortlink-inventory.md ----------
L = SL.read_text(encoding='utf-8').split('\n')
assert L[-1] == '' and L[-2] == '', (L[-1], L[-2])
s0 = '\n'.join(L)
assert s0.count('时点：Round 364（2027-01-02）') == 1
assert s0.count('473,966') == 3, s0.count('473,966')
assert s0.count('| `map.html` | 147,429 | 24 | 22 |') == 1
assert s0.count('| `now.html` | 21,967 | 26 | 24 |') == 1
assert s0.count('| `index.html` | 66,636 | 19 | 18 |') == 1

s1 = s0.replace('时点：Round 364（2027-01-02）', '时点：Round 366（2027-01-02）')
s1 = s1.replace('页面合计 473,966 字节', '页面合计 475,250 字节')
s1 = s1.replace('| `map.html` | 147,429 | 24 | 22 |', '| `map.html` | 148,259 | 24 | 22 |')
s1 = s1.replace('| `now.html` | 21,967 | 26 | 24 |', '| `now.html` | 21,884 | 26 | 24 |')
s1 = s1.replace('| `index.html` | 66,636 | 19 | 18 |', '| `index.html` | 67,173 | 19 | 18 |')

SEG_SL = (
    'Round 365 只补台账，站点正文一个字节没动（三页仍 147,429 / 21,967 / 66,636），'
    'Round 366 三页一笔落地后合到 475,250：`map.html` 接上第 362 行（761 字节、连换行 762，两段表后句各续 34）到 148,259；'
    '`now.html` 两张新卡（508 与 385）换掉 `round-359`、`round-358` 两张，四卡 365–360，台账句净短 6，到 21,884；'
    '`index.html` 的 `Latest` 续 R364 与 R365 两段 537 字节，到 67,173。三页 236,032 → 237,316，十六页 473,966 → 475,250。'
    '图床短链这一轮无增减，仍二百六十七处、逐页相加二百三十二、去重一百七十一个；'
    '页面里的外链皆为三十天签名票据，到期需替换。'
)
s2 = s1.rstrip('\n') + '\n\n' + SEG_SL + '\n\n'
SL.write_text(s2, encoding='utf-8')

print('publish-checks', len(s.encode()), '->', len(PC.read_text(encoding='utf-8').encode()))
print('shortlink', len(s0.encode()), '->', len(SL.read_text(encoding='utf-8').encode()))

if os.environ.get('DRY'):
    sys.exit(0)
