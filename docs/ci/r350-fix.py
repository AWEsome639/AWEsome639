import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PAIRS = [('合 70），到 134,485（长 1,112）', '合 68），到 134,485（长 1,112）')]


def run(rel):
    p = ROOT / rel
    s = p.read_text()
    for old, new in PAIRS:
        assert s.count(old) == 1, (rel, s.count(old))
        s = s.replace(old, new, 1)
    return p, s


if os.environ.get('DRY'):
    for rel, want in (('docs/publish-checks.md', 92771), ('docs/shortlink-inventory.md', 61944)):
        p = ROOT / rel
        assert len(p.read_text().encode()) == want, rel
    for rel in ('docs/publish-checks.md', 'docs/shortlink-inventory.md'):
        p, s = run(rel)
        print(rel, len(s.encode()), s.count('合 68）'))
    sys.exit(0)

for rel in ('docs/publish-checks.md', 'docs/shortlink-inventory.md'):
    p, s = run(rel)
    p.write_text(s)
    print(rel, len(s.encode()))
