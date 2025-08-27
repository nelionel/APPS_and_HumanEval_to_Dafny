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
        _SRC = "n = int(input())\na = input()\ns = input()\nd1, d2 = [], []\nfor q in range(n):\n    if a[q] == 'a' and s[q] == 'b':\n        d1.append(q+1)\n    elif a[q] == 'b' and s[q] == 'a':\n        d2.append(q+1)\nif (len(d1)+len(d2)) % 2 == 1:\n    print(-1)\nelse:\n    print((len(d1)+len(d2))//2+len(d1) % 2)\n    for q in range(1, len(d1), 2):\n        print(d1[q-1], d1[q])\n    for q in range(1, len(d2), 2):\n        print(d2[q-1], d2[q])\n    if len(d1) % 2 == 1:\n        print(d1[-1], d1[-1])\n        print(d1[-1], d2[-1])\n"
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
