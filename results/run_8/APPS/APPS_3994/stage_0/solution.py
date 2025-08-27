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
        _SRC = "n = int(input())\ns = input()\nused = [0] * n\nfor i in range(n):\n  if s[i] == '0':\n    used[i] = False\n  else:\n    used[i] = True\na = [0] * n\nb = [0] * n\nfor i in range(n):\n  a[i], b[i] = list(map(int, input().split()))\n\nans = 0\nfor time in range(500):\n  for i in range(n):\n    if time >= b[i] and (time - b[i]) % a[i] == 0:\n      used[i] = not used[i]\n  cnt = 0\n  for i in range(n):\n    if used[i]:\n      cnt += 1\n  ans = max(ans, cnt)\nprint(ans)\n"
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
