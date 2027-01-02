#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R431 建档订正：`round-431.md` 第四节第一条那句下标说明写得含混（「108 已从 426 变成 428
之后的那张」），本笔只改这一句，改成按克隆现量与插卡后现量分开说。

只动一个文件，字节与 sha1 两头都锁。DRY=1 只打印不落盘。
"""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DOC = ROOT / 'docs/rounds/round-431.md'

BEFORE = (9382, '74085fa3d208376910ae4b7b434944850a57de2e')
AFTER = (9509, '18b68deb1d2c367d78e3672d33f7a66f2e452759')

OLD = '本轮 106 仍是 428、但 108 已从 426 变成 428 之后的那张。'
NEW = ('本轮克隆时 `N[106]` 还是 428 那一卡、`N[108]` 还是 426，可一旦按模板在 `N[:106]` '
       '插进两张新卡，`N[108]` 就变成 428，下标一动，后面写死的数全跟着错位。')


def main() -> int:
    dry = os.environ.get('DRY') == '1'
    txt = DOC.read_text(encoding='utf-8')
    size0 = len(txt.encode())
    sha0 = hashlib.sha1(txt.encode()).hexdigest()
    print('改前：%d 字节，sha1 %s' % (size0, sha0))
    assert (size0, sha0) == BEFORE, (size0, sha0)

    assert txt.count(OLD) == 1, txt.count(OLD)
    out = txt.replace(OLD, NEW)
    size1 = len(out.encode())
    sha1 = hashlib.sha1(out.encode()).hexdigest()
    print('改后：%d 字节（%+d），sha1 %s' % (size1, size1 - size0, sha1))
    assert (size1, sha1) == AFTER, (size1, sha1)
    assert out.count(OLD) == 0 and out.count('下标一动，后面写死的数全跟着错位。') == 1
    assert out.count('## 四、坑（本轮五条）') == 1

    if dry:
        print('DRY：不落盘')
        return 0
    DOC.write_text(out, encoding='utf-8')
    print('已落盘')
    return 0


if __name__ == '__main__':
    sys.exit(main())
