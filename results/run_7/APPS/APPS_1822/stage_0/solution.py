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
        _SRC = "n, x = list(map(int, input().split()))\nlink1 = list(map(int, input().split()))\nlink2 = [0] * (n + 1)\nfor i, v in enumerate(link1, 1):\n    if v != 0:\n        link2[v] = i\n\n\ntable = [False] * n\ntable[0] = True\nfor i, v in enumerate(link1, 1):\n    if v == 0:\n        len = 0\n        flag = False\n        now = i\n        while now:\n            len += 1\n            if now == x:\n                flag = True\n                pos = len\n            now = link2[now]\n        if not flag:\n            for j in reversed(list(range(n - len))):\n                if table[j]:\n                    table[j + len] = True\nfor i in range(n):\n    if table[i]:\n        print(i + pos)\n"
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
