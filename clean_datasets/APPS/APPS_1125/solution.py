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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\n\nif n == 2:\n  if a[0] >= a[1] and (a[0] - a[1]) % 2 == 0:\n    print((a[0] - a[1]) // 2)\n  else:\n    print(-1)\nelse:\n  num = 0\n  for i in range(2, n):\n    num ^= a[i]\n  \n  _and = (a[0] + a[1] - num)\n  if  _and % 2 != 0 or a[0] < _and // 2 or (_and // 2) & num != 0:\n    print(-1)\n  else:\n    _and //= 2\n    \n    max_2 = 1\n    while max_2 <= num:\n      max_2 *= 2\n    \n    a0 = _and\n    while max_2 >= 1:\n      if num & max_2 != 0 and a0 + max_2 <= a[0]:\n        a0 += max_2\n      max_2 //= 2\n    \n    if a0 != 0:\n      print(a[0] - a0)\n    else:\n      print(-1)"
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
