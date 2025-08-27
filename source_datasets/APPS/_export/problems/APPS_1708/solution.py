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
        _SRC = "n, m = map(int, input().split())\na = list(map(int, input().split()))\nc = list(map(int, input().split()))\nmc = sorted(((y, x) for x, y in enumerate(c)), reverse=True)\nfor _ in range(m):\n    t, d = map(int, input().split())\n    t -= 1\n    if a[t] >= d:\n        print(c[t] * d)\n        a[t] -= d\n    else:\n        x = a[t] * c[t]\n        d -= a[t]\n        a[t] = 0\n        while d:\n            if not mc:\n                print(0)\n                break\n            cost, index = mc[-1]\n            if a[index] >= d:\n                x += cost * d\n                a[index] -= d\n                d = 0\n            else:\n                x += cost * a[index]\n                d -= a[index]\n                a[index] = 0\n            if a[index] == 0:\n                mc.pop()\n        else:\n            print(x)"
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
