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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\nd = []\nfor i in range(1, n):\n    d.append(a[i] - a[i - 1])\nd.append(a[0] - a[n - 1])\ncnt = 0\nfor i in range(0, n):\n    if d[i] < 0:\n        cnt += 1\n        pos = i\nif cnt == 0:\n    print(0)\nelif cnt > 1:\n    print(-1)\nelse:\n    print(n - pos - 1)\n"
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
