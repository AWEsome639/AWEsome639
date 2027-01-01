import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / "docs/publish-checks.md"
SL = ROOT / "docs/shortlink-inventory.md"

P1 = "跨轮抄来的尺寸，落笔前再量一遍。这一轮的索引载荷写 `assert len(L[i].encode()) == 845`，头一遍就红：真值 1344。845 是上一轮量行时按字符数记下的，抄进断言里就成了「字节」。凡是台账里跨轮引用的数，写进断言之前先在现量上量一次；常数宁可留空、让断言的报错把真值念出来，也别照抄。"

P2 = "插行前后把标签配平各验一次。`map.html` 的 §06 表先断 `<table` 与 `</table>` 各四处，插完新行再断一遍仍各四处；插行位置用两条锚一起卡——上一行 `startswith('<tr><td>323</td>')`、下一行 `== '    </table>'` 全等，比单看行号稳，也不怕前面几轮把行挪过。"

P3 = "插卡、删卡、验序，三步分开。`now.html` 四张卡不按下标硬删：先插新卡，再按完整 href 重扫一遍找出被挤掉的那张、`del`，最后第三遍扫出剩下四条断顺序。下标在插入之后就位移了，一步到底最容易删错行；三遍扫描各写各的循环，读起来也比复用旧下标清楚。"

BUL = "Round 325 一笔三页、长 1,639 字节，到 410,136（首破四十一万之后第三轮）。`map.html` 补第 324 行（一条 `<tr>` 831 字节），两段「表已排到第 N 行」各添一句（上一段改到第 324 行并续「第 324 行是 Round 325 补的」、下一段改到第 323 行并续「第 323 行是 Round 324 补的」，各 34 字节），到 108,276（长 900）；`now.html` 四张卡从 320–323 换到 321–324，新卡 474 字节、挤掉的 320 那行 484，台账句五处替换字数全等，相抵净短 10 字节，全页到 21,786；`index.html` 的 `Latest` 补 R324 一段、末句改指 `round-324`、到 43,074（长 749）。三页合计 409,497 → 410,136（+1,639）。短链仍二百六十七处，这一轮一张未增。"

s = PC.read_text(encoding="utf-8")
assert len(s.encode()) == 58987, len(s.encode())
assert s.endswith("替换前就知道自己抓对了行。\n"), repr(s[-30:])
out_p = s.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"

t = SL.read_text(encoding="utf-8")
assert len(t.encode()) == 46682, len(t.encode())
T = t.split("\n")
assert T[2].startswith("时点：Round 324"), T[2][:20]
assert T[2].count("409,497") == 1
T[2] = T[2].replace("Round 324", "Round 325", 1).replace("409,497", "410,136", 1)
assert T[2].count("Round 325") == 1 and T[2].count("410,136") == 1

rows = {"| `map.html` | 107,376 | 24 | 22 |": "| `map.html` | 108,276 | 24 | 22 |",
        "| `now.html` | 21,796 | 26 | 24 |": "| `now.html` | 21,786 | 26 | 24 |",
        "| `index.html` | 42,325 | 19 | 18 |": "| `index.html` | 43,074 | 19 | 18 |"}
for old, new in rows.items():
    hits = [i for i, x in enumerate(T) if x == old]
    assert len(hits) == 1, (old, hits)
    T[hits[0]] = new
assert T[10].startswith("| `map.html` | 108,276 |"), T[10]
assert T[13].startswith("| `now.html` | 21,786 |"), T[13]
assert T[15].startswith("| `index.html` | 43,074 |"), T[15]

body = "\n".join(T)
assert body.endswith("短链仍二百六十七处，这一轮一张未增。\n"), repr(body[-30:])
out_s = body.rstrip("\n") + "\n\n" + BUL + "\n"

print("pc", len(out_p.encode()), len(out_p.encode()) - 58987)
print("sl", len(out_s.encode()), len(out_s.encode()) - 46682)

if os.environ.get("DRY"):
    sys.exit(0)

PC.write_text(out_p, encoding="utf-8")
SL.write_text(out_s, encoding="utf-8")
print("written")
