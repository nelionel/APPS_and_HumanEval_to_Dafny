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
        _SRC = "n, l, r = list(map(int, input().split()))\nread = lambda: list(map(int, input().split()))\na = list(read())\np = list(read())\nd = [(a[i], p[i], i) for i in range(n)]\nd.sort(key = lambda x: x[1])\ncur = l - d[0][0]\nb = [0] * n\nfor i in range(n):\n    ind = d[i][2]\n    b[ind] = a[ind] + cur\n    if b[ind] < l:\n        cur = l - a[ind]\n        b[ind] = l\n    cur += 1\nif max(b) > r: \n    print(-1)\n    return\nprint(' '.join(map(str, b)))\n"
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
