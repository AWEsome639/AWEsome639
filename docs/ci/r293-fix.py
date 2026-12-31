import hashlib, pathlib

def size(p): return len(pathlib.Path(p).read_bytes())
def sha1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'docs/rounds/round-293.md': (4575, '0d0f53ebf16813475f590c993214ab35c7894e45'),
}

OPS = {
    'docs/rounds/round-293.md': [
        ('- 这一份建档 4,7xx 字节。', '- 这一份建档 4,575 字节。'),
    ],
}

for p, (sz, h) in EXPECT.items():
    assert size(p) == sz, (p, 'size', size(p), sz)
    assert sha1(p) == h, (p, 'sha1', sha1(p))

for p, ops in OPS.items():
    s = pathlib.Path(p).read_text(encoding='utf-8')
    for old, new in ops:
        c = s.count(old)
        assert c == 1, (p, 'count', c, old[:60])
        assert len(old.encode()) == len(new.encode()), (p, 'width', old, new)
        s = s.replace(old, new)
    pathlib.Path(p).write_text(s, encoding='utf-8')
    print(p, EXPECT[p][0], '->', len(s.encode()))
