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
        _SRC = "n, q = list(map(int, input().split()))\ns = input()\nfor _ in range(q):\n    l, r = list(map(int, input().split()))\n    t = list(s[l-1:r])\n    p, d = 0, 1\n    res = [0] * 10\n    while 0 <= p < len(t):\n        if '0' <= t[p] <= '9':\n            k = int(t[p])\n            res[k] += 1\n            if k > 0:\n                t[p] = str(k-1)\n                p += d\n            else:\n                t.pop(p)\n                if d == -1:\n                    p += d\n        else:\n            d = -1 if t[p] == '<' else 1\n            if 0 <= p+d < len(t) and not ('0' <= t[p+d] <= '9'):\n                t.pop(p)\n                if d == -1:\n                    p += d\n            else:\n                p += d\n    print(*res)\n"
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
