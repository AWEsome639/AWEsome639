import io, subprocess

def rd(p):
    return io.open(p, encoding="utf-8").read()

def rep(s, a, b, n=1):
    assert s.count(a) == n, "anchor %r count=%d" % (a[:46], s.count(a))
    return s.replace(a, b, n)

P1 = ("Round 297 记的是「干跑只验逻辑，不当数」这半个教训。压缩载荷时把行文改短了几句，干跑量到的 86,396 / 104,027 / 81,005 就都落了空，真值是 86,390 / 104,031 / 80,959。"
      "锚的唯一性、插入位置、结构性断言，这些干跑一样验得动；但字节只能等落地后再量：`git ls-tree -l FETCH_HEAD` 量到的才算数，干跑出来的只能当参考。")

P2 = ("同一轮还抓到一个自指的错。`now.html` 台账句里那句「补记页多少字节」是照干跑的 86,396 写的，落地实为 86,390，差六个字节；同一轮内另起一笔 "
      "`33dcbe4` 将它改成八万六千三百九十，页从 22,070 落定 22,067。凡句子要写「自己刚才改过的那一页多少字节」，都得等那一笔落地再回填，不能从预测抄。")

P3 = ("补一句尾行的事。四份台账里只有这一份不带尾换行，另三份都带；载荷里原写了一条「本份结尾必无换行」的断言，跑下去直接报错，"
      "因为这一份其实也带。凡拿前一轮的尾行结论当断言，先 `tail -c 1 | xxd` 量一遂再写，不要沿用印象。")

p = "docs/publish-checks.md"
s = rd(p)
s = s.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
assert s.count("干跑只验逻辑") == 1
assert s.count("补一句尾行的事") == 1
assert s.endswith("\n")
io.open(p, "w", encoding="utf-8", newline="").write(s)

p = "docs/shortlink-inventory.md"
s = rd(p)
s = rep(s, "时点：Round 296（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 367,897 字节。",
          "时点：Round 297（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 369,319 字节。")
s = rep(s, "| `map.html` | 80,028 | 24 | 22 |", "| `map.html` | 80,959 | 24 | 22 |")
s = rep(s, "| `now.html` | 22,041 | 26 | 24 |", "| `now.html` | 22,067 | 26 | 24 |")
s = rep(s, "| `index.html` | 27,894 | 19 | 18 |", "| `index.html` | 28,359 | 19 | 18 |")
BUL = ("\n- Round 297 换数到 R297 截面：`map.html` 接上第 296 行、表后句改到第 296 行并注明这一行是 R297 补的、到 80,959（长 931 字节，几乎全在新增那一行与表后半句）；"
       "`now.html` 的四张卡从 292–295 换到 293–296、先到 22,070，随后一笔把台账句里自报的补记页字节从 86,396 改成 86,390（那数是照干跑抄的），落定 22,067；"
       "`index.html` 的 `Latest` 补 R296 一段、末句改指 `round-296`、到 28,359（长 465 字节）；三页合计 367,897 → 369,319（+1,422），短链一处未增，仍是二百六十七处、去重一百七十一个。")
s = s.rstrip("\n") + BUL + "\n"
assert s.count("Round 297 换数到 R297 截面") == 1
assert s.count("369,319") == 2
assert s.count("80,959") == 2
io.open(p, "w", encoding="utf-8", newline="").write(s)

subprocess.check_call(["git", "add", "docs/publish-checks.md", "docs/shortlink-inventory.md"])
subprocess.check_call(["git", "commit", "-m", "docs: ledgers A to round 297"])
subprocess.check_call(["git", "push", "origin", "main"])
