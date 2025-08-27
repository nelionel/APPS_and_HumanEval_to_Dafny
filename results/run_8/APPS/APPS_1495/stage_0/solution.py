import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "#!/usr/bin/env python\n# -*- coding: utf-8 -*-\nfrom collections import defaultdict\n\nn = int(input())\nA = list(map(int,input().split()))\npattern = set()\nfor a in A:\n    p = []\n    while a > 0:\n        if a in pattern:\n            break\n        p.append(a)\n        a = a//2\n    pattern |= set(p)\n\ndef check(v):\n    ret = 0\n    for a in A:\n        count = 0\n        while a != 0:\n            if v == a or (v % a == 0 and (v//a)&-(v//a) == v//a):\n                ret += len(bin(v//a))-3\n                break\n            if (v%a == 0 and (v//a)&-(v//a) == v//a) and a < v:\n                return 1e12\n            a = a//2\n            ret += 1\n        else:\n            return 1e12\n    return ret\n\nans = 1e12\nfor p in pattern:\n    ret = check(p)\n    ans = ans if ans < ret else ret\nprint(ans)\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
