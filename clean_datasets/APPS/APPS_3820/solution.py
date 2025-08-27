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
        _SRC = "#!/usr/bin/env python3\ndef solve(n, m, s, t):\n    if '*' in s:\n        l, r = s.split('*')\n        return len(l) + len(r) <= len(t) and t.startswith(l) and t.endswith(r)\n    else:\n        return s == t\n\nn, m = list(map(int, input().split()))\ns = input()\nt = input()\nprint(['NO', 'YES'][solve(n, m, s, t)])\n"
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
