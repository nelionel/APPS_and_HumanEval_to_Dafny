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
        _SRC = "def upc(c):\n    if c >= 'a' and c <= 'z':\n        c = chr(ord(c) - ord('a') + ord('A'))\n    return c\na1, a2 = {}, {}\nfor i in input():\n    if i in a1:\n        a1[i] += 1\n    else:\n        a1[i] = 1\nfor i in input():\n    if i in a2:\n        a2[i] += 1\n    else:\n        a2[i] = 1\nr1, r2 = 0, 0\na3, a4 = {}, {}\nfor k in a1:\n    v = a1[k]\n    if not k in a2:\n        continue\n    c = min(v, a2[k])\n    a2[k] -= c\n    a1[k] -= c\n    r1 += c\nfor k in a1:\n    v = a1[k]\n    c = upc(k)\n    if c in a3:\n        a3[c] += v\n    else:\n        a3[c] = v\nfor k in a2:\n    v = a2[k]\n    c = upc(k)\n    if c in a4:\n        a4[c] += v\n    else:\n        a4[c] = v\nfor k in a3:\n    if not k in a4:\n        continue\n    v = a3[k]\n    c = min(v, a4[k])\n    a3[k] -= c\n    a4[k] -= c\n    r2 += c\nprint(r1, r2)\n"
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
