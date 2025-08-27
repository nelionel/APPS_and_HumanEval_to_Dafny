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
        _SRC = "inf = 10 ** 6\nn = int(input())\na = list(map(int, input().split()))\ndist = [inf] * n\nfor i in range(len(a)):\n    if not a[i]:\n        dist[i] = 0\n        cur = 1\n        i1 = i\n        while i1 - 1 > - 1 and a[i1 - 1] != 0:\n            dist[i1 - 1] = min(dist[i1 - 1], cur)\n            i1 -= 1\n            cur += 1\n        i1 = i\n        cur = 1\n        while i1 + 1 < n and a[i1 + 1] != 0:\n            dist[i1 + 1] = min(dist[i1 + 1], cur)\n            i1 += 1\n            cur += 1\nprint(*dist)"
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
