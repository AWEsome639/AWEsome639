import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = (
    "这一轮将三处常数又各现量了一遍：`map.html` 里以 `<tr><td>` 开头的行上一轮二百二十处、插一行后二百二十一处；"
    "同一串当子串数是三百四十四处与三百四十五处，两把尺混用必红。`now.html` 里删掉 329 那张卡之后 `round-329.md` 全页归零；"
    "`index.html` 末行改指之后 `round-332` 也归零——上一轮数到的那两处，正是末行里 `href` 与链接文字各一处。"
)
P2 = (
    "这一轮三页一共长 1,616 字节：`map.html` 接上第 333 行（新行 914 字节，两段表后句各续 34 字节，到 117,367）；"
    "`now.html` 四张卡从 332–329 换到 333–330，新卡 561 字节、挤掉的 329 那行 582，台账句三处替换净长正六，相抵净短十五字节，全页到 22,160；"
    "`index.html` 的 `Latest` 补 R333 一段并将末句改指 `round-333`，到 49,012（长 648）。三页 186,923 → 188,539，十六页 426,473。"
)
P3 = (
    "这一轮的坑不在数上，在「照抄」上：上一轮档案里 `publish-checks.md` 的真尾句不能照抄，实际文件收在「正是末行里 `href` 与链接文字各一处」，"
    "档案里的句子只当线索，`endswith` 要现读；一个名字在页内出现几次也得现量，`round-331` 那两处都在末行、改指之后一并归零。"
)

PC = ROOT / "docs/publish-checks.md"
s = PC.read_text()
assert len(s.encode()) == 69261, len(s.encode())
assert s.endswith("正是末行里 `href` 与链接文字各一处。\n")
s2 = s.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
assert s2.count("这一轮三页一共长 1,616") == 1
print("publish-checks", len(s.encode()), "->", len(s2.encode()))

SL = ROOT / "docs/shortlink-inventory.md"
t = SL.read_text()
assert len(t.encode()) == 52050, len(t.encode())
L = t.split("\n")
assert L[2].startswith("时点：Round 333（2027-01-01）")
assert L[2].count("页面合计 424,857 字节") == 1
L[2] = L[2].replace("时点：Round 333（2027-01-01）", "时点：Round 334（2027-01-01）").replace("页面合计 424,857 字节", "页面合计 426,473 字节")
for k, old, new in [(10, "| `map.html` | 116,384 | 24 | 22 |", "| `map.html` | 117,367 | 24 | 22 |"),
                    (13, "| `now.html` | 22,175 | 26 | 24 |", "| `now.html` | 22,160 | 26 | 24 |"),
                    (15, "| `index.html` | 48,364 | 19 | 18 |", "| `index.html` | 49,012 | 19 | 18 |")]:
    assert L[k] == old, (k, L[k])
    L[k] = new
NEW = (
    "Round 334 三页再长 1,616 字节：`map.html` 接上第 333 行（新行 914 字节，两段表后句各续 34 字节），到 117,367（长 983）；"
    "`now.html` 四张卡从 332–329 换到 333–330，新卡 561 字节、挤掉的 329 那行 582，台账句三处替换净长正六字节，相抵净短十五字节，全页到 22,160；"
    "`index.html` 的 `Latest` 补 R333 一段、末句改指 `round-333`，到 49,012（长 648）。三页 186,923 → 188,539，十六页合计 424,857 → 426,473。"
)
t2 = "\n".join(L).rstrip("\n") + "\n\n" + NEW + "\n"
assert t2.count("426,473") == 3, t2.count("426,473")
assert t2.count("424,857") == 2, t2.count("424,857")
print("shortlink", len(t.encode()), "->", len(t2.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

PC.write_text(s2)
SL.write_text(t2)
