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
        _SRC = "n = int(input())\na = [int(x) for x in input().split()]\na.sort()\nmod = 10 ** 9 + 7\n\ndef p(p):\n  ans = 1\n  for i in range(p):\n    ans *= 2\n    ans %= mod\n  return ans\n\nif n % 2 == 1:\n  res = True\n  for i in range(n):\n    if a[i] != ((i + 1) // 2) * 2:\n      res = False\n  if res:\n    print(p(n // 2))\n  else:\n    print(0)\n    \nelse:\n  res = True\n  for i in range(n):\n    if a[i] != (i // 2) * 2 + 1:\n      res = False\n  if res:\n    print(p(n // 2))\n  else:\n    print(0)"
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
