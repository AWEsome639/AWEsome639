import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = """这一轮三页一共长 1,637 字节：`map.html` 接上第 326 行、`now.html` 四张卡从 322–325 换到 323–326、`index.html` 的 `Latest` 补 R326 一段并将末句改指 `round-326`。三页 174,596 → 176,233，十六页 412,530 → 414,167。因数已按现量重述过，这一轮直接拿上一轮落库后的真值加本轮增量，不再从账面推。"""

P2 = """表行数与份数句要从上一轮页面里读，不按轮次自推。第 326 行接上时写「一百七十六条 → 一百七十七条」、份数句写二百九十一份，两个数都取自 Round 326 落库后的页面。按 `N−36+1` 推一次也能中，但错一次就要多推一支只改一处的补丁，不划算；读上一轮页面这一步只花一条 `git show`。"""

P3 = """一页三处 `</table>`、两段几乎一样的表后句，是这一页最容易改错的地方。这一轮先按 `<tr><td>325</td>` 定行、再断下一行全等 `    </table>`；两段表后句按「行首四个空格可省、句内那个数字必现」两条定位，一处一行改，改完再数「表已排到第 326 行」与「表已排到第 325 行」各一次。两支载荷推上去都与本机稿对过：索引那支体积差在注释上、行为一致（干跑与落地都是 128,331 / 136,983），站点那支 `cmp` 全等。"""

S6 = """Round 327 三页再长 1,637 字节：`map.html` 接上第 326 行（新行 999 字节，两段表后句各续 34 字节），到 110,240（长 1,067）；`now.html` 四张卡从 322–325 换到 323–326，新卡 527 字节、挤掉的 322 那行 477，台账句五处替换净长三字节，相抵净长五十三字节，全页到 21,856；`index.html` 的 `Latest` 补 R326 一段、末句改指 `round-326`，到 44,137（长 517）。三页 174,596 → 176,233，十六页合计 412,530 → 414,167，仍只认逐页现量相加。"""

a = ROOT / "docs/publish-checks.md"
sa = a.read_text(encoding="utf-8")
assert sa.endswith("比一轮一轮猜快得多。\n"), repr(sa[-40:])
out_a = sa.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
assert out_a.count("414,167") == 1 and out_a.count("176,233") == 1

b = ROOT / "docs/shortlink-inventory.md"
sb = b.read_text(encoding="utf-8")
L = sb.split("\n")
assert L[2].startswith("时点：Round 326（2027-01-01）。") and "412,530" in L[2], L[2][:40]
L[2] = ("时点：Round 327（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，"
        "全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 414,167 字节"
        "（Round 320 起账面高记的六十六字节、Round 325 少记的一千，已在 Round 326 按逐页现量一并订正，此后只认现量）。")
for old, new in [("| `map.html` | 109,173 | 24 | 22 |", "| `map.html` | 110,240 | 24 | 22 |"),
                 ("| `now.html` | 21,803 | 26 | 24 |", "| `now.html` | 21,856 | 26 | 24 |"),
                 ("| `index.html` | 43,620 | 19 | 18 |", "| `index.html` | 44,137 | 19 | 18 |")]:
    got = [k for k, l in enumerate(L) if l == old]
    assert len(got) == 1, (old, got)
    L[got[0]] = new
out_b = "\n".join(L).rstrip("\n") + "\n\n" + S6 + "\n"
assert out_b.count("| `map.html` | 110,240 | 24 | 22 |") == 1
assert out_b.count("| `now.html` | 21,856 | 26 | 24 |") == 1
assert out_b.count("| `index.html` | 44,137 | 19 | 18 |") == 1
assert out_b.count("414,167") == 2, out_b.count("414,167")

if os.environ.get("DRY"):
    print("checks", len(sa.encode()), "->", len(out_a.encode()))
    print("shortlink", len(sb.encode()), "->", len(out_b.encode()))
    sys.exit(0)

a.write_text(out_a, encoding="utf-8")
b.write_text(out_b, encoding="utf-8")
print("checks", len(out_a.encode()))
print("shortlink", len(out_b.encode()))
