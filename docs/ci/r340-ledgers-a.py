import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PUB = ROOT / 'docs/publish-checks.md'
SLI = ROOT / 'docs/shortlink-inventory.md'

P1 = '这一轮的两处坑都在常数与位置上：`docs/rounds/README.md` 里 `Round 339` 出现几次，头版猜了三、真值二（份数句那一处加新段一处）；`now.html` 删卡之后重扫 `<ul class="now">`，装卡片的是第二处，页首第一节那个列表是第一处，取错了就删错行。'
P2 = '三页增量 1,094 减 22 加 626，得 1,698，十六页 434,879 → 436,577（`e0cc435`）。`now.html` 反而短了二十二字节：新卡 554 减掉挤掉的 335 那行 570，台账句五处替换里只换字不改长短。'
P3 = '这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第十八轮。'
P4 = '另记索引两页落地 145,099 与 151,737，与干跑一字不差。'

s = PUB.read_text()
assert len(s.encode()) == 75863, len(s.encode())
assert s.count('434,879') == 1, s.count('434,879')
assert s.count('143,918') == 1
assert s.count('150,547') == 1
assert s.count('436,577') == 0
assert s.endswith('另记索引两页落地 143,918 与 150,547，与干跑一字不差。\n'), repr(s[-40:])
out = s.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n' + P4 + '\n'
assert out.count('436,577') == 1
assert out.count('434,879') == 2, out.count('434,879')
assert out.count('145,099') == 1
assert out.endswith('与干跑一字不差。\n')
print('publish-checks', len(s.encode()), '->', len(out.encode()))

t = SLI.read_text()
assert len(t.encode()) == 55309, len(t.encode())
assert t.count('434,879') == 2, t.count('434,879')
assert t.count('436,577') == 0
TL = t.split('\n')
assert TL[2].count('Round 339（2027-01-01）') == 1
assert TL[2].count('页面合计 434,879 字节') == 1
TL[2] = TL[2].replace('Round 339（2027-01-01）', 'Round 340（2027-01-01）').replace('页面合计 434,879 字节', '页面合计 436,577 字节')
for k, old, new in [(10, '122,409', '123,503'), (13, '22,202', '22,180'), (15, '52,334', '52,960')]:
    assert TL[k].count(old) == 1, (k, old)
    assert TL[k].startswith('| `'), TL[k][:12]
    TL[k] = TL[k].replace(old, new)
assert TL[-1] == ''
assert TL[-2].startswith('Round 339 三页再长')
SEC = 'Round 340 三页再长 1,698 字节：`map.html` 接上第 339 行（新行 1,025 字节、连换行 1,026，两段表后句各续一句并推到 339 与 338），到 123,503（长 1,094）；`now.html` 四张卡从 338–335 换到 339–336，新卡 554 字节、挤掉的 335 那行 570，台账句五处替换只换字不改长短，相抵净短二十二字节，全页到 22,180；`index.html` 的 `Latest` 补 R339 一段并将末句改指 `round-339`，到 52,960（长 626）。三页 196,945 → 198,643，十六页 436,577。'
TL = TL[:-1] + [SEC, '']
outt = '\n'.join(TL)
assert outt.count('436,577') == 2, outt.count('436,577')
assert outt.count('434,879') == 1, outt.count('434,879')
assert outt.count('123,503') == 2
assert outt.count('22,180') == 2
assert outt.count('52,960') == 2
assert outt.count('196,945') == 1
assert outt.count('198,643') == 1
assert outt.endswith('\n')
print('shortlink-inventory', len(t.encode()), '->', len(outt.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PUB.write_text(out)
SLI.write_text(outt)
