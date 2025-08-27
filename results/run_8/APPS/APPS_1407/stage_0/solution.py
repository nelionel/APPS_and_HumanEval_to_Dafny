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
        _SRC = "maxn = 100100\nar = [1 for i in range(maxn)]\nar[0], ar[1] = 0, 0\n\nfor i in range(2, maxn):\n  if ar[i]:\n    for j in range(i, (maxn - 1) // i + 1):\n      ar[i * j] = 0\n\ndst = maxn\nd = [dst for i in range(maxn)]\n\nfor i in reversed(list(range(maxn))):\n  if ar[i]: dst = 0\n  d[i] = min(d[i], dst)\n  dst += 1\n\nn, m = list(map(int, input().split()))\ng = [[int(x) for x in input().split()] for _ in range(n)]\ng = [[d[x] for x in y] for y in g]\ntmpsharon = min([sum(x) for x in g] + [sum(x) for x in zip(*g)])\nprint(tmpsharon)\n\n"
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
