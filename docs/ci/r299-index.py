import io, subprocess

p1 = 'docs/rounds/index-tail.md'
p2 = 'docs/rounds/README.md'

TAIL_ROW = '| 298 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-298.md` | 索引两页接上第 297 行（补记页表行一百四十八 → 一百四十九条、主索引份数句推到 Round 297 / 二百六十二份），「维护口径」又添一条「一页落两次只记最后落定」；站点三页一笔：map 补第 297 行、表后句改到 297 并注明补行轮次，Now 四卡换 294–297、台账句到 `round-297.md`、一百四十八行、八万七千八百三十九字节，首页 `Latest` 补 R297 一段；四份描述型台账分两支收口到 370,503，顺手订正核对单末尾一处「量一遂」；末者建档 | index-tail 86,390 → 87,839、主索引 104,031 → 104,658 · `a101978`；map 80,959 → 81,837、now 22,067 → 21,952、index 28,359 → 28,780 · `d0f200b`；核对单 32,803 → 33,751、短链总账 29,387 → 29,994 · `9e21c99`；阅读地图 69,587 → 70,080、导航审计 23,231 → 23,687 · `b93fe3f`；round-298 新建 3,719 · `73e60eb` |'

MAIN_ROW = '| 298 | 2027-01-01 | [round-298.md](round-298.md) | 索引两页接上第 297 行：补记页 86,390 → 87,839、主索引 104,031 → 104,658、份数句到二百六十二份（`a101978`）；站点三页一笔：map 补第 297 行、到 81,837，now 四卡换 294–297、到 21,952，首页 `Latest` 补 R297 一段、到 28,780（`d0f200b`），十六页合计 370,503；四份描述型台账分两支收口（`9e21c99` / `b93fe3f`），核对单顺手订正一处「量一遂」；建档 3,719（`73e60eb`） |'

OLD_CNT = 'Round 36 到 Round 297，共二百六十二份'
NEW_CNT = 'Round 36 到 Round 298，共二百六十三份'

LESSON = 'Round 298 把「干跑只验逻辑」拆成两种情形：一字不改地搬运已有行文，干跑量与落地量完等；改过句子才只作逻辑校验。另记一个抄锚的坑：从 `repr()` 读会多带一个引号，照抄必不中。'


def rd(p):
    return io.open(p, encoding='utf-8').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


s = rd(p1)
lines = s.split('\n')
hits = [i for i, l in enumerate(lines) if l.startswith('| 297 | 站点 ')]
assert len(hits) == 1, hits
i = hits[0]
assert lines[i + 1] == '', repr(lines[i + 1])
lines.insert(i + 1, TAIL_ROW)
s = '\n'.join(lines)
assert s.count(TAIL_ROW) == 1
assert '| 298 | 站点 ' in s
wr(p1, s)
print('index-tail', len(s.encode('utf-8')))

s = rd(p2)
lines = s.split('\n')
assert len([l for l in lines if l.startswith(OLD_CNT)]) == 1
lines = [l.replace(OLD_CNT, NEW_CNT) if l.startswith(OLD_CNT) else l for l in lines]
idx19 = [i for i, l in enumerate(lines) if l.startswith(NEW_CNT)]
assert len(idx19) == 1
j = idx19[0]
assert lines[j].rstrip().endswith('三条教训写进了核对单：字节不当预测、尾行先量、历史段里的旧数不算脏。'), lines[j][-60:]
lines[j] = lines[j].rstrip() + ' ' + LESSON
hits = [i for i, l in enumerate(lines) if l.startswith('| 297 | 2027-01-01 | [round-297.md]')]
assert len(hits) == 1, hits
k = hits[0]
lines.insert(k + 1, MAIN_ROW)
s = '\n'.join(lines)
assert s.count(MAIN_ROW) == 1
assert NEW_CNT in s and '共二百六十二份' not in s
assert s.count(LESSON) == 1
wr(p2, s)
print('README', len(s.encode('utf-8')))

subprocess.check_call(['git', 'add', p1, p2])
subprocess.check_call(['git', 'commit', '-q', '-m', 'docs: index two pages to round 298'])
subprocess.check_call(['git', 'push', '-q', 'origin', 'HEAD:main'])
print('pushed')
