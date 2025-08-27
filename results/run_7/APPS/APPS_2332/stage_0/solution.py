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
        _SRC = "n, k, m = list(map(int, input().split()))\nw = list(input().split())\n\nlk = {}\nfor i in range(n):\n    lk[w[i]] = i\n\nc = list(map(int, input().split()))\n\nm = [10**19] * k\ngr = [0] * n\n\nfor i in range(k):\n    g = list(map(int, input().split()))\n    for j in g[1:]:\n        m[i] = min(m[i], c[j - 1])\n        gr[j - 1] = i\n\nlet = input().split()\nres = 0\nfor word in let:\n    res += m[gr[lk[word]]]\n\nprint(res)\n"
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
