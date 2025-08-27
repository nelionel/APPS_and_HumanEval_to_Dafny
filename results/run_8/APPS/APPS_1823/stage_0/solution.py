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
        _SRC = "n, k = map(int, input().split())\nt = list(map(int, input().split()))\nt = [t[0]] + [t[i] for i in range(1, len(t)) if t[i] != t[i - 1]]\np = [0] * (k + 1)\nfor i in range(1, len(t) - 1):\n    if t[i - 1] == t[i + 1]: p[t[i]] += 2\n    else: p[t[i]] += 1\np[t[0]] += 1\np[t[-1]] += 1\nprint(p.index(max(p)))"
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
