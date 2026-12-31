import io, subprocess

def rd(p):
    return io.open(p, encoding="utf-8").read()

def rep(s, a, b, n=1):
    assert s.count(a) == n, "anchor %r count=%d" % (a[:46], s.count(a))
    return s.replace(a, b, n)

# ---- reading-map.md ----
p = "docs/reading-map.md"
s = rd(p)
s = rep(s, "当轮（Round 296）的 `wc -c` 实测值", "当轮（Round 297）的 `wc -c` 实测值")
s = rep(s, "| 首页 | `index.html` | 27,894 | `4af767e` |", "| 首页 | `index.html` | 28,359 | `3e4eebc` |")
s = rep(s, "| Map | `map.html` | 80,028 | `4af767e` |", "| Map | `map.html` | 80,959 | `3e4eebc` |")
s = rep(s, "| Now | `now.html` | 22,041 | `4af767e` |", "| Now | `now.html` | 22,067 | `33dcbe4` |")
s = rep(s, "| 主索引 | 同仓 `docs/rounds/README.md` | 103,380 字节 | 一轮一行，表体止于第 295 行 |",
          "| 主索引 | 同仓 `docs/rounds/README.md` | 104,031 字节 | 一轮一行，表体止于第 296 行 |")
s = rep(s, "| 补记 | 同仓 `docs/rounds/index-tail.md` | 85,117 字节，表行一百四十六条（含表头两行，数据 153–295，另有一行是第 225 行的归属订正） |",
          "| 补记 | 同仓 `docs/rounds/index-tail.md` | 86,390 字节，表行一百四十七条（含表头两行，数据 153–296，另有一行是第 225 行的归属订正） |")

PARA = ("Round 297 将「干跑只验逻辑，不当数」验实了：主页索引两页接上第 296 行、到 86,390 与 104,031（`0371180`），站点三页推前一轮——"
        "`map.html` 补第 296 行、到 80,959，`now.html` 四卡换到 293–296、台账句到 `round-296.md` / 二百六十一份 / 一百四十七行 / 86,390 字节、到 22,070（`3e4eebc`），"
        "`index.html` 的 `Latest` 补 R296 一段、末句改指 `round-296`、到 28,359；`now.html` 里自报的补记页字节照干跑抄成了 86,396，另起一笔改成 86,390、落在 22,067（`33dcbe4`）。"
        "四份描述型台账分两支收口到十六页合计 367,897 → 369,319（+931 +26 +465）。")
s = s.rstrip("\n") + "\n\n" + PARA + "\n"
assert s.count("Round 297 将「干跑只验逻辑") == 1
assert s.count("28,359") == 2 and s.count("80,959") == 2 and s.count("22,067") == 2
assert s.count("27,894") == 1 and s.count("80,028") == 1 and s.count("22,041") == 1
io.open(p, "w", encoding="utf-8", newline="").write(s)

# ---- site-nav-audit.md ----
p = "docs/site-nav-audit.md"
s = rd(p)
s = rep(s, "| `index.html` | 27,894 | 16 | — |", "| `index.html` | 28,359 | 16 | — |")
s = rep(s, "| `map.html` | 80,028 | 12 | —", "| `map.html` | 80,959 | 12 | —")
s = rep(s, "| `now.html` | 22,041 | 11 | — （首页写作 `./`） |", "| `now.html` | 22,067 | 11 | — （首页写作 `./`） |")
s = rep(s, "R296 补第 295 行", "R296 补第 295 行，R297 补第 296 行")
s = rep(s, "R296 复算 367,897。", "R296 复算 367,897，R297 复算 369,319。")
BUL = ("\n- R297（2027-01-01）：`map.html` 轮次表接上第 296 行、到 80,959，`now.html` 的四张卡换到 293–296、到 22,070，"
       "`index.html` 的 `Latest` 补 R296 一段、末句改指 `round-296`、到 28,359（三页同笔 `3e4eebc`）；"
       "`now.html` 台账句里自报的补记页字节照干跑抄成了 86,396，另起一笔改成 86,390、到 22,067（`33dcbe4`）；"
       "本表十六行的字节跟着换，nav 条数与缺口一栏未动，十六页合计到 369,319。")
s = s.rstrip("\n") + BUL + "\n"
assert s.count("R297 复算 369,319") == 1
assert s.count("R297（2027-01-01）") == 1
assert s.count("27,894") == 0 and s.count("80,028") == 0 and s.count("22,041") == 0
io.open(p, "w", encoding="utf-8", newline="").write(s)

subprocess.check_call(["git", "add", "docs/reading-map.md", "docs/site-nav-audit.md"])
subprocess.check_call(["git", "commit", "-m", "docs: ledgers B to round 297"])
subprocess.check_call(["git", "push", "origin", "main"])
