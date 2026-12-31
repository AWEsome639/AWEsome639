import io, subprocess

def rd(p):
    return io.open(p, encoding="utf-8").read()

def wr(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)

def rep(s, a, b, n=1):
    assert s.count(a) == n, "anchor %r count=%d" % (a[:40], s.count(a))
    return s.replace(a, b, n)

ROW = "| 297 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-297.md` | 索引两页接上第 296 行（补记页表行一百四十七 → 一百四十八条、主索引份数句推到 Round 296 / 二百六十一份），方法页的入口接上两页、不再是一页孤岛；站点三页一笔：map 补第 296 行、表后句改到 297 并注明补行轮次，Now 四卡整块换 293–296、台账句到 `round-296.md`、一百四十七行、八万六千三百九十字节，首页 `Latest` 补 R296 一段，另有 `33dcbe4` 一笔订正 Now 自报字节；四份描述型台账分两支收口到 369,319；末者建档 | index-tail 85,117 → 86,390、主索引 103,380 → 104,031 · `0371180`；map 80,028 → 80,959、now 22,041 → 22,067、index 27,894 → 28,359 · `3e4eebc` 与 `33dcbe4`；核对单 31,678 → 32,803、短链总账 28,757 → 29,387 · `eed4ac8`；阅读地图 68,918 → 69,587、导航审计 22,711 → 23,231 · `3517ac9`；round-297 新建 3,793 · `ca09bdf` |"

ROWR = "| 297 | 2027-01-01 | [round-297.md](round-297.md) | 索引两页接上第 296 行：补记页 85,117 → 86,390、主索引 103,380 → 104,031、份数句到二百六十一份（`0371180`），方法页入口接上两页；站点两笔 `3e4eebc` / `33dcbe4`，map 80,028 → 80,959、Now 22,041 → 22,067、首页 27,894 → 28,359；四份描述型台账分两支收口到十六页合计 369,319（`eed4ac8` / `3517ac9`）；建档 3,793（`ca09bdf`） |"

BUL = "\n- 一页若在同一轮里落了两次（先落正文、再订正自报的字节），表里的「改前 → 改后」只记最后落定的那一笔，中间那个值写进这一行的括号；`now.html` 的 Round 297 便是 22,041 → 22,070 → 22,067。"

p = "docs/rounds/index-tail.md"
s = rd(p)
L = s.split("\n")
idx = [k for k, x in enumerate(L) if x.startswith("| 296 | 站点 ")]
assert len(idx) == 1, "row 296 count=%d" % len(idx)
i = idx[0]
assert L[i + 1] == "", "row 296 not last row"
L.insert(i + 1, ROW)
s = "\n".join(L)
assert s.count("| 297 | 站点 ") == 1
s = rep(s, "只做反查，不重复正文。", "只做反查，不重复正文。" + BUL)
assert s.count("22,041 → 22,070 → 22,067") == 1
wr(p, s)

p = "docs/rounds/README.md"
s = rd(p)
s = rep(s, "Round 36 到 Round 296，共二百六十一份，", "Round 36 到 Round 297，共二百六十二份，")
s = rep(s, "三个判落地的信号是什么。", "三个判落地的信号是什么。Round 297 一轮六笔数据提交，四次运行里三次红跑，三条教训写进了核对单：字节不当预测、尾行先量、历史段里的旧数不算脏。")
L = s.split("\n")
idx = [k for k, x in enumerate(L) if x.startswith("| 296 | 2027-01-01 |")]
assert len(idx) == 1, "readme row 296 count=%d" % len(idx)
L.insert(idx[0] + 1, ROWR)
s = "\n".join(L)
assert s.count("| 297 | 2027-01-01 |") == 1
assert s.count("Round 36 到 Round 297，共二百六十二份") == 1
wr(p, s)

subprocess.check_call(["git", "add", "docs/rounds/index-tail.md", "docs/rounds/README.md"])
subprocess.check_call(["git", "commit", "-m", "docs: rounds index to 297"])
subprocess.check_call(["git", "push", "origin", "main"])
