import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

PC = [
    "表行数与份数句要从上一轮页面里读，不按轮次自推。第 332 行接上时写「一百八十二条 → 一百八十三条」、份数句写二百九十七份，两个数都取自 Round 332 落库后的页面。按 `N−36+1` 推一次也能中，但错一次就要多推一支只改一处的补丁，不如读一行。",
    "这一轮三页一共长 1,714 字节：`map.html` 接上第 332 行、`now.html` 四张卡从 331–328 换到 332–329、`index.html` 的 `Latest` 补 R332 一段并将末句改指 `round-332`。三页 185,209 → 186,923，十六页 424,857。",
    "这一轮将三处常数又各现量了一遍：`map.html` 里以 `<tr><td>` 开头的行上一轮二百一十九处、插一行后二百二十处；同一串当子串数是三百四十三处与三百四十四处，两把尺混用必红。`now.html` 里删掉 328 那张卡之后 `round-328.md` 全页归零；`index.html` 末行改指之后 `round-331` 也归零——上一轮数到的那两处，正是末行里 `href` 与链接文字各一处。",
]

SL_PARA = (
    "Round 333 三页再长 1,714 字节：`map.html` 接上第 332 行（新行 914 字节，两段表后句各续 34 字节），"
    "到 116,384（长 983）；`now.html` 四张卡从 331–328 换到 332–329，新卡 572 字节、挤掉的 328 那行 539，"
    "台账句五处替换净长负六字节，相抵净长二十七字节，全页到 22,175；`index.html` 的 `Latest` 补 R332 一段、"
    "末句改指 `round-332`，到 48,364（长 704）。"
)

# ---------- publish-checks.md ----------
p1 = ROOT / "docs/publish-checks.md"
s1 = p1.read_text()
assert len(s1.encode()) == 68223, len(s1.encode())
assert s1.endswith("上一轮数到的两处正是末行里的两处。\n")
assert s1.count("1,714 字节") == 0
o1 = s1.rstrip("\n") + "\n\n" + "\n\n".join(PC) + "\n"
assert o1.count("十六页 424,857") == 1

# ---------- shortlink-inventory.md ----------
p2 = ROOT / "docs/shortlink-inventory.md"
s2 = p2.read_text()
assert len(s2.encode()) == 51607, len(s2.encode())
assert s2.count("423,143") == 2
assert s2.count("424,857") == 0
B = s2.split("\n")
assert B[2].count("时点：Round 332（2027-01-01）") == 1
assert B[2].count("页面合计 423,143 字节") == 1
B[2] = B[2].replace("时点：Round 332（2027-01-01）", "时点：Round 333（2027-01-01）")
B[2] = B[2].replace("页面合计 423,143 字节", "页面合计 424,857 字节")

for idx, old, new in [
    (10, "| `map.html` | 115,401 | 24 | 22 |", "| `map.html` | 116,384 | 24 | 22 |"),
    (13, "| `now.html` | 22,148 | 26 | 24 |", "| `now.html` | 22,175 | 26 | 24 |"),
    (15, "| `index.html` | 47,660 | 19 | 18 |", "| `index.html` | 48,364 | 19 | 18 |"),
]:
    assert B[idx] == old, (idx, B[idx])
    B[idx] = new

assert B[-1] == ""
B = B[:-1] + ["", SL_PARA, ""]
o2 = "\n".join(B)
assert o2.count("423,143") == 1
assert o2.count("424,857") == 1
assert o2.count("Round 333") == 2
assert o2.endswith("\n")

print("publish-checks", len(s1.encode()), "->", len(o1.encode()), [len(x.encode()) for x in PC])
print("shortlink", len(s2.encode()), "->", len(o2.encode()), "para", len(SL_PARA.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p1.write_text(o1)
p2.write_text(o2)
