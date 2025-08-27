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
        _SRC = "n, m, k = list(map(int, input().split()))\ndeadstep = [0] * (n+1)\nbadmem = [False] * (k+1)\na = [0] * (n+1)\nfor i in range(1, n+1):\n    a[i] = [0] + list(map(int, input().split()))\nfor step in range(1, m+1):\n    t = [0] * (k+1)\n    for i in range(1, n+1):\n        if deadstep[i] == 0 and a[i][step] != 0:\n            t[a[i][step]] += 1\n    for j in range(1, k+1):\n        if t[j] > 1:\n            badmem[j] = True\n    for i in range(1, n+1):\n        if deadstep[i] == 0 and badmem[a[i][step]]:\n            deadstep[i] = step\nfor i in range(1, n+1):\n    print(deadstep[i])\n"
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
