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
        _SRC = "#!/usr/bin/env python3\n\nfrom functools import cmp_to_key\ndef cmpEqLen(a, b):\n    if a < b:\n        return -1\n    elif a > b:\n        return 1\n    else:\n        return 0\n\ndef compare(a, b):\n    alen = len(a)\n    blen = len(b)\n    if alen == blen:\n        return cmpEqLen(a, b)\n    l = min(alen, blen)\n    c = cmpEqLen(a[:l], b[:l])\n    if c != 0:\n        return c\n\n    if alen > blen:\n        return -compare(a[:l], a[l:])\n    else:\n        return compare(b[:l], b[l:])\n\nN = int(input())\narr = [input() for _ in range(N)]\narr.sort(key=cmp_to_key(compare))\nprint(''.join(arr))\n"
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
