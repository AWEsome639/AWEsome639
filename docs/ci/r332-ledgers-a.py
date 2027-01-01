import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DRY = os.environ.get("DRY")

P1 = (
    "表行数与份数句要从上一轮页面里读，不按轮次自推。第 331 行接上时写「一百八十一条 → 一百八十二条」、"
    "份数句写二百九十六份，两个数都取自 Round 331 落库后的页面。按 `N−36+1` 推一次也能中，"
    "但错一次就要多推一支只改一处的补丁，不如读一行。"
)
P2 = (
    "这一轮三页一共长 1,645 字节：`map.html` 接上第 331 行、`now.html` 四张卡从 326–329 换到 327–330、"
    "`index.html` 的 `Latest` 补 R331 一段并将末句改指 `round-331`。三页 183,564 → 185,209，"
    "十六页 421,498 → 423,143。合计仍只认十六页现量相加，上一轮那个数只当参照。"
)
P3 = (
    "这一轮把三处常数都重新现量过，没有一个沿用上一轮：`map.html` 里以 `<tr><td>` 开头的行上一轮二百一十八处、"
    "插一行后二百一十九处；同一串若当子串数，则是三百四十二处与三百四十三处，按行首数与按子串数是两把尺，混用必红。"
    "`now.html` 里删掉 327 那张卡之后 `round-327.md` 全页归零，上一轮那个一是卡里那一处；"
    "`index.html` 末行改指之后 `round-330` 也归零，上一轮数到的两处正是末行里的两处。"
)

p = ROOT / "docs/publish-checks.md"
s = p.read_text()
assert len(s.encode()) == 67022, len(s.encode())
assert s.endswith("三条都得逐页现量再写。\n")
out = s.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
assert out.endswith(P3 + "\n")
assert out.count("423,143") == 1
print("checks", len(s.encode()), "->", len(out.encode()), "paras", len(P1.encode()), len(P2.encode()), len(P3.encode()))

q = ROOT / "docs/shortlink-inventory.md"
t = q.read_text()
assert len(t.encode()) == 51101, len(t.encode())
L = t.split("\n")
assert L[2].startswith("时点：Round 331（2027-01-01）。"), L[2][:40]
assert L[2].count("Round 331") == 1
assert L[2].count("421,498") == 1
L[2] = L[2].replace("时点：Round 331（2027-01-01）。", "时点：Round 332（2027-01-01）。").replace("421,498", "423,143")
assert L[10] == "| `map.html` | 114,421 | 24 | 22 |", L[10]
assert L[13] == "| `now.html` | 22,122 | 26 | 24 |", L[13]
assert L[15] == "| `index.html` | 47,021 | 19 | 18 |", L[15]
L[10] = "| `map.html` | 115,401 | 24 | 22 |"
L[13] = "| `now.html` | 22,148 | 26 | 24 |"
L[15] = "| `index.html` | 47,660 | 19 | 18 |"
assert L[189].startswith("Round 331 三页再长 1,753 字节"), L[189][:40]
assert L[190] == ""
P6 = (
    "Round 332 三页再长 1,645 字节：`map.html` 接上第 331 行（新行 911 字节，两段表后句各续 34 字节），"
    "到 115,401（长 980）；`now.html` 四张卡从 326–329 换到 327–330，新卡 565 字节、挤掉的 327 那行 539，"
    "台账句五处替换净长零字节，相抵净长二十六字节，全页到 22,148；`index.html` 的 `Latest` 补 R331 一段、"
    "末句改指 `round-331`，到 47,660（长 639）。三页 183,564 → 185,209，十六页合计 421,498 → 423,143。"
)
L = L[:-1] + [P6, ""]
out2 = "\n".join(L)
assert out2.count("423,143") == 2
assert out2.count("421,498") == 2
assert out2.count("Round 332") == 2
assert out2.count("Round 331") == 1
print("shortlink", len(t.encode()), "->", len(out2.encode()), "para", len(P6.encode()))

if DRY:
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
