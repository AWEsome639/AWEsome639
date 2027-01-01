import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = '表行数与份数句要从上一轮页面里读，不按轮次自推。第 330 行接上时写「一百八十条 → 一百八十一条」、份数句写二百九十五份，两个数都取自 Round 330 落库后的页面。按 `N−36+1` 推一次也能中，但错一次就要多推一支只改一处的补丁，不如读一行。'
P2 = '这一轮三页一共长 1,753 字节：`map.html` 接上第 330 行、`now.html` 四张卡从 329–326 换到 330–327、`index.html` 的 `Latest` 补 R330 一段并将末句改指 `round-330`。三页 181,811 → 183,564，十六页 419,745 → 421,498。合计仍只认十六页现量相加，上一轮那个数只当参照。'
P3 = '这一轮将「先现量」又走了一遍，换了一处常数的来源：`map.html` 里以 `<tr><td>` 开头的行上一轮是二百一十六处、这一轮是二百一十七处，插一行后是二百一十八处；常数若照上一轮抄，第一次断言就红。另一头是两个同名不同数：`map.html` 里旧档案名只一处（`<code>` 里那一个），`index.html` 末行改指前倒有两处（href 与链接文字）；`site-nav-audit.md` 里合计也只出现一处。三条都得逐页现量再写。'

p = ROOT / "docs/publish-checks.md"
s = p.read_text()
assert len(s.encode()) == 65830, len(s.encode())
assert s.endswith("按「全局唯一」去替换会连带改到上一段。\n"), s[-40:]
add = P1 + "\n\n" + P2 + "\n\n" + P3
out = s.rstrip("\n") + "\n\n" + add + "\n"
assert out.count("421,498") == 1
assert out.endswith("\n")

# ---------------- shortlink-inventory.md ----------------
q = ROOT / "docs/shortlink-inventory.md"
t = q.read_text()
assert len(t.encode()) == 50604, len(t.encode())
T = t.split("\n")
assert T[2].startswith("时点：Round 330（2027-01-01）。"), T[2][:30]
assert T[2].count("419,745") == 1
T[2] = T[2].replace("时点：Round 330（2027-01-01）。", "时点：Round 331（2027-01-01）。").replace("页面合计 419,745 字节", "页面合计 421,498 字节")
assert T[2].count("421,498") == 1 and T[2].count("419,745") == 0

for k, old, new in [
    (10, "| `map.html` | 113,378 |", "| `map.html` | 114,421 |"),
    (13, "| `now.html` | 22,058 |", "| `now.html` | 22,122 |"),
    (15, "| `index.html` | 46,375 |", "| `index.html` | 47,021 |"),
]:
    assert T[k].startswith(old), (k, T[k][:40])
    T[k] = T[k].replace(old, new)

TAIL = 'Round 331 三页再长 1,753 字节：`map.html` 接上第 330 行（新行 974 字节，两段表后句各续 34 字节），到 114,421（长 1,043）；`now.html` 四张卡从 329–326 换到 330–327，新卡 588 字节、挤掉的 326 那行 527，台账句净长三字节，相抵净长六十四字节，全页到 22,122；`index.html` 的 `Latest` 补 R330 一段、末句改指 `round-330`，到 47,021（长 646）。三页 181,811 → 183,564，十六页合计 419,745 → 421,498。'

while T and T[-1] == "":
    T.pop()
T += ["", TAIL, ""]
out2 = "\n".join(T)
assert out2.count(TAIL) == 1
assert out2.count("421,498") == 2
assert out2.endswith("\n")

print("publish-checks", len(s.encode()), "->", len(out.encode()), "d", len(out.encode()) - len(s.encode()))
print("shortlink", len(t.encode()), "->", len(out2.encode()), "d", len(out2.encode()) - len(t.encode()))
print("P1", len(P1.encode()), "P2", len(P2.encode()), "P3", len(P3.encode()), "TAIL", len(TAIL.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
