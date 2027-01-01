from pathlib import Path

P = Path(__file__).resolve().parent / 'r336-ledgers-a.py'
s = P.read_text()
i = s.index('PA = ')
j = s.index('\n\nPB = ')
new = "PA = '这一轮三处常数先现量再写：`map.html` 里以 `<tr><td>` 开头的行上一轮二百二十二、插一行后二百二十三；同一串当子串数是三百四十六与三百四十七。'"
s = s[:i] + new + s[j:]
P.write_text(s)
print('fix r336-ledgers-a', len(s.encode()))
