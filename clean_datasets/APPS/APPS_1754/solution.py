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
        _SRC = "n, m, k = map(int, input().split())\nsch = [0 for i in range(m)]\np = list(map(int, input().split()))\ns = list(map(int, input().split()))\nc = list(map(int, input().split()))\nfor i in range(n):\n    sch[s[i] - 1] = max(sch[s[i] - 1], p[i])\nres = 0\nfor i in c:\n    i -= 1\n    res += p[i] != sch[s[i] - 1]\nprint(res)"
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
