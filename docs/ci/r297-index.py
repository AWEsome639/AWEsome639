import io, subprocess

def rd(p):
    return io.open(p, encoding="utf-8").read()

def wr(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)

def rep(s, a, b, n=1):
    assert s.count(a) == n, "anchor %r count=%d" % (a[:40], s.count(a))
    return s.replace(a, b, n)

ROW = "| 296 | 站点 `map.html`、`now.html`、`index.html`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/how-a-round-works.md`、`docs/rounds/round-296.md` | 索引两页接上第 295 行（补记页表行一百四十六 → 一百四十七条、主索引份数句推到 Round 295 / 二百六十份），表后另开一份方法页讲一刻钟里的次序与两支台账的分法；站点三页一笔：map 补第 295 行、表后句改到 296 并注明补行轮次，Now 四卡整块换 292–295、台账句到 `round-295.md`、一百四十六行、八万五千一百十七字节，首页 `Latest` 补 R296 一段；四份描述型台账分两支收口到 367,897；末者建档 | index-tail 83,859 → 85,117、主索引 102,863 → 103,380 · `ff7d8cf`；map 78,992 → 80,028、now 22,010 → 22,041、index 27,371 → 27,894 · `4af767e`；四份台账 · `148de4a` 与 `9a2a7b2`；方法页新建 2,735 · `e2b5f2e`；round-296 新建 4,040 · `9293815` |"

ROWR = "| 296 | 2027-01-01 | [round-296.md](round-296.md) | 索引两页接上第 295 行：补记页 83,859 → 85,117、主索引 102,863 → 103,380、份数句到二百六十份（`ff7d8cf`）；站点三页一笔，map 78,992 → 80,028、Now 22,010 → 22,041、首页 27,371 → 27,894（`4af767e`）；四份描述型台账分两支收口到十六页合计 367,897（`148de4a` / `9a2a7b2`）；新开方法页 `docs/rounds/how-a-round-works.md` 2,735（`e2b5f2e`）；建档 4,040（`9293815`） |"

BUL = "\n- 一刻钟里的次序、四份台账为何分两支、怎么判提交真落地，写在 `docs/rounds/how-a-round-works.md`；那页不记数字，只记顺序与判据。"

p = "docs/rounds/index-tail.md"
s = rd(p)
L = s.split("\n")
idx = [k for k, x in enumerate(L) if x.startswith("| 295 | 站点 ")]
assert len(idx) == 1, "row 295 count=%d" % len(idx)
i = idx[0]
assert L[i + 1] == "", "row 295 not last row"
L.insert(i + 1, ROW)
s = "\n".join(L)
assert s.count("| 296 | 站点 ") == 1
s = rep(s, "不重复正文。", "不重复正文。" + BUL)
assert s.count("how-a-round-works.md") == 2
wr(p, s)

p = "docs/rounds/README.md"
s = rd(p)
s = rep(s, "Round 36 到 Round 295，共二百六十份，", "Round 36 到 Round 296，共二百六十一份，")
s = rep(s, "剥缩进那一步不再有。", "剥缩进那一步不再有。Round 296 另开一页 `how-a-round-works.md`，讲一刻钟里只做哪四件事、四份台账为何分两支、三个判落地的信号是什么。")
L = s.split("\n")
idx = [k for k, x in enumerate(L) if x.startswith("| 295 | 2027-01-01 |")]
assert len(idx) == 1, "readme row 295 count=%d" % len(idx)
L.insert(idx[0] + 1, ROWR)
s = "\n".join(L)
assert s.count("| 296 | 2027-01-01 |") == 1
assert s.count("how-a-round-works.md") == 2
assert s.count("Round 36 到 Round 296，共二百六十一份") == 1
wr(p, s)

subprocess.check_call(["git", "add", "docs/rounds/index-tail.md", "docs/rounds/README.md"])
subprocess.check_call(["git", "commit", "-m", "docs: rounds index to 296"])
subprocess.check_call(["git", "push", "origin", "main"])
