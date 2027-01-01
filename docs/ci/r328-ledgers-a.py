import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = """这一轮三页一共长 1,881 字节：`map.html` 接上第 327 行、`now.html` 四张卡从 323–326 换到 324–327、`index.html` 的 `Latest` 补 R327 一段并将末句改指 `round-327`。三页 176,233 → 178,114，十六页 414,167 → 416,048。合计仍只认十六页现量相加，上一轮那个数只当参照。"""

P2 = """表行数与份数句要从上一轮页面里读，不按轮次自推。第 327 行接上时写「一百七十七条 → 一百七十八条」、份数句写二百九十二份，两个数都取自 Round 327 落库后的页面。按 `N−36+1` 推一次也能中，但错一次就要多推一支只改一处的补丁，不如读一行。"""

P3 = """这一轮在定位上又添一条判据：`map.html` 里带 `<p style="margin-top:14px">` 的段有三处，不止两处，多出来那处在页尾、与表后那两段无关。按样式去取会取到三处，得连同句里的「表已排到第」一起认，再用句内的数字分开那两段；这一条是干跑头一遍就撞上的，撞在「段落数应为二」那句断言上。两支载荷推上去都与本机稿对过：索引那支体积差在注释上、行为一致（干跑与落地都是 129,878 / 138,366），站点那支 `cmp` 全等。"""

S6 = """Round 328 三页再长 1,881 字节：`map.html` 接上第 327 行（新行 998 字节，两段表后句各续 33 字节左右），到 111,286（长 1,046）；`now.html` 四张卡从 323–326 换到 324–327，新卡 528 字节、挤掉的 323 那行 477，台账句五处替换净长十一字节，相抵净长六十二字节，全页到 21,918；`index.html` 的 `Latest` 补 R327 一段、末句改指 `round-327`，到 44,910（长 773）。三页 176,233 → 178,114，十六页合计 414,167 → 416,048。"""

a = ROOT / "docs/publish-checks.md"
sa = a.read_text(encoding="utf-8")
assert sa.endswith("站点那支 `cmp` 全等。\n"), repr(sa[-40:])
out_a = sa.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
assert out_a.count("416,048") == 1 and out_a.count("178,114") == 1

b = ROOT / "docs/shortlink-inventory.md"
sb = b.read_text(encoding="utf-8")
L = sb.split("\n")
assert L[2].startswith("时点：Round 327（2027-01-01）。") and "414,167" in L[2], L[2][:40]
L[2] = ("时点：Round 328（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，"
        "全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 416,048 字节"
        "（Round 320 起账面高记的六十六字节、Round 325 少记的一千，已在 Round 326 按逐页现量一并订正，此后只认现量）。")
for old, new in [("| `map.html` | 110,240 | 24 | 22 |", "| `map.html` | 111,286 | 24 | 22 |"),
                 ("| `now.html` | 21,856 | 26 | 24 |", "| `now.html` | 21,918 | 26 | 24 |"),
                 ("| `index.html` | 44,137 | 19 | 18 |", "| `index.html` | 44,910 | 19 | 18 |")]:
    got = [k for k, l in enumerate(L) if l == old]
    assert len(got) == 1, (old, got)
    L[got[0]] = new
out_b = "\n".join(L).rstrip("\n") + "\n\n" + S6 + "\n"
assert out_b.count("| `map.html` | 111,286 | 24 | 22 |") == 1
assert out_b.count("| `now.html` | 21,918 | 26 | 24 |") == 1
assert out_b.count("| `index.html` | 44,910 | 19 | 18 |") == 1
assert out_b.count("416,048") == 2, out_b.count("416,048")

if os.environ.get("DRY"):
    print("checks", len(sa.encode()), "->", len(out_a.encode()))
    print("shortlink", len(sb.encode()), "->", len(out_b.encode()))
    sys.exit(0)

a.write_text(out_a, encoding="utf-8")
b.write_text(out_b, encoding="utf-8")
print("checks", len(out_a.encode()))
print("shortlink", len(out_b.encode()))
