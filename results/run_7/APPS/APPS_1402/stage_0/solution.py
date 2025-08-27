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
        _SRC = "n, s = int(input()), 0\ns1, s2 = str(input()), str(input())\nb1, b2 = False, False\nfor i in range(n):\n  if s1[i] != '?' and s2[i] != '?':\n    if ord(s1[i]) < ord(s2[i]):\n      b1 = True\n    if ord(s1[i]) > ord(s2[i]):\n      b2 = True\n  s += (s1[i] == '?') + (s2[i] == '?')\nans1, ans2, ans3 = 1, 1, 1\nfor i in range(n):\n  if s1[i] == '?' and s2[i] == '?':\n    ans1 = (ans1 * 55) % 1000000007\n    ans2 = (ans2 * 55) % 1000000007\n    ans3 = (ans3 * 10) % 1000000007\n  elif s1[i] == '?':\n    ans1 = (ans1 * (ord(s2[i]) - ord('0') + 1)) % 1000000007\n    ans2 = (ans2 * (10 - ord(s2[i]) + ord('0'))) % 1000000007\n  elif s2[i] == '?':\n    ans1 = (ans1 * (10 - ord(s1[i]) + ord('0'))) % 1000000007\n    ans2 = (ans2 * (ord(s1[i]) - ord('0') + 1)) % 1000000007\nprint((10 ** s - (not b2) * ans1 - (not b1) * ans2 + (not b1 and not b2) * ans3) % 1000000007)"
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
