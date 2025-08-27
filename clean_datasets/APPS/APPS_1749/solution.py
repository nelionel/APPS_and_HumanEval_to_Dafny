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
        _SRC = "n, l, r = map(int, input().split())\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\nc = []\nd = []\n\nisOk = 0\n\nfor i in range(0, l - 1):\n    if a[i] != b[i]:\n        isOk = 1\n\nfor i in range(r, n):\n    if a[i] != b[i]:\n        isOk = 1\n\nfor i in range(l - 1, r):\n    c.append(a[i])\n    d.append(b[i])\n\nc.sort()\nd.sort()\n\nif c != d:\n    isOk = 1\n\nif isOk == 1:\n    print(\"LIE\")\nelse:\n    print(\"TRUTH\")"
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
