import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = "这一轮三页一共长 1,861 字节：`map.html` 接上第 328 行、`now.html` 四张卡从 324–327 换到 325–328、`index.html` 的 `Latest` 补 R328 一段并将末句改指 `round-328`。三页 178,114 → 179,975，十六页 416,048 → 417,909。合计仍只认十六页现量相加，上一轮那个数只当参照。"
P2 = "表行数与份数句要从上一轮页面里读，不按轮次自推。第 328 行接上时写「一百七十八条 → 一百七十九条」、份数句写二百九十三份，两个数都取自 Round 328 落库后的页面。按 `N−36+1` 推一次也能中，但错一次就要多推一支只改一处的补丁，不如读一行。"
P3 = "这一轮在笔数上又添一条判据：建档页开头那句「五笔数据」要与文末列出的六份提交对上，写差了就得另推一笔只改一个字的补丁，白花一次提交。两支载荷推上去都与本机稿对过：索引那支体积差在注释上、行为一致（干跑与落地都是 131,395 / 139,681），站点那支 `cmp` 全等。"
S6 = "Round 329 三页再长 1,861 字节：`map.html` 接上第 328 行（新行 977 字节，两段表后句各续 34 字节），到 112,332（长 1,046）；`now.html` 四张卡从 324–327 换到 325–328，新卡 539 字节、挤掉的 324 那行 474，台账句五处替换净长零字节，相抵净长六十五字节，全页到 21,983；`index.html` 的 `Latest` 补 R328 一段、末句改指 `round-328`，到 45,660（长 750）。三页 178,114 → 179,975，十六页合计 416,048 → 417,909。"

# ---- publish-checks.md
p1 = ROOT / "docs/publish-checks.md"
s1 = p1.read_text()
assert len(s1.encode()) == 63669, len(s1.encode())
assert s1.endswith("站点那支 `cmp` 全等。\n")
t = s1.rstrip("\n")
t = t + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
out1 = t
assert out1.count("Round 329") == 0
assert out1.count("417,909") == 1
assert out1.count("179,975") == 1
assert "站点那支 `cmp` 全等。\n" in out1

# ---- shortlink-inventory.md
p2 = ROOT / "docs/shortlink-inventory.md"
s2 = p2.read_text()
assert len(s2.encode()) == 49595, len(s2.encode())
U = s2.split("\n")
assert U[2].startswith("时点：Round 328（2027-01-01）。")
assert U[2].count("416,048") == 1
assert U[10] == "| `map.html` | 111,286 | 24 | 22 |"
assert U[13] == "| `now.html` | 21,918 | 26 | 24 |"
assert U[15] == "| `index.html` | 44,910 | 19 | 18 |"
U[2] = U[2].replace("时点：Round 328", "时点：Round 329", 1)
U[2] = U[2].replace("页面合计 416,048 字节", "页面合计 417,909 字节", 1)
U[10] = "| `map.html` | 112,332 | 24 | 22 |"
U[13] = "| `now.html` | 21,983 | 26 | 24 |"
U[15] = "| `index.html` | 45,660 | 19 | 18 |"
t2 = "\n".join(U)
assert t2.count("416,048") == 1
assert t2.count("417,909") == 1
t2 = t2.rstrip("\n")
t2 = t2 + "\n\n" + S6 + "\n"
out2 = t2
assert out2.count("Round 329") == 2
assert out2.count("416,048") == 2
assert out2.count("417,909") == 2

print("publish-checks", len(s1.encode()), "->", len(out1.encode()), "delta", len(out1.encode()) - len(s1.encode()))
print("shortlink", len(s2.encode()), "->", len(out2.encode()), "delta", len(out2.encode()) - len(s2.encode()))
print("p1", len(P1.encode()), "p2", len(P2.encode()), "p3", len(P3.encode()), "s6", len(S6.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p1.write_text(out1)
p2.write_text(out2)
