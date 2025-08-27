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
        _SRC = "n, m = map(int, input().split())\nmi = 100000000000000\nts = \"\"\ndef num_d(a, b):\n  t = 0\n  for x in range(len(a)):\n    if a[x] != b[x]:\n      t += 1\n  return t\ns, t = input(), input()\nfor x in range(m-n+1):\n  d = num_d(s, t[x:x+n])\n  if d < mi:\n    mi = d\n    ts = t[x:x+n]\nprint(mi)\nfor x in range(n):\n  if s[x] != ts[x]:\n    print(x+1, end=\" \")\n"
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
