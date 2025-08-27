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
        _SRC = "n, m = map(int, input().split())\nx = list(map(int, input().split()))\n\nfoo = [0 for _ in range(2+n)]\n\nfor i in range(1, m) :\n    p, q = x[i-1], x[i]\n\n    if p == q : continue\n\n    r = min(p, q)\n\n    s = max(p, q)\n\n    foo[0] += abs(p-q)\n    foo[r] -= abs(p-q)\n    foo[r] += max(p, q) - 1\n    foo[r+1] -= max(p, q) - 1\n\n    foo[r+1] += abs(p-q)-1\n    foo[s] -= abs(p-q)-1\n\n    foo[s] += min(p, q)\n    foo[s+1] -= min(p, q)\n\n    foo[s+1] += abs(p-q)\n    foo[n+1] -= abs(p-q)\n\n    # print(p, q, foo)\n\nfor i in range(1,n+1) :\n    foo[i] += foo[i-1]\n    print(foo[i], end=' ')\nprint()\n"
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
