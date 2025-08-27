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
        _SRC = "N = int(input())\ns = []\n\nfor i in range(N):\n  s.append(int(input()))\n  \nS = sum(s)\n\nif S%10 != 0:\n  print(S)\nelse:\n  b = True\n  for j in range(N):\n    if  s[j]%10 == 0:\n      continue\n    else:\n      b = False\n  if b:\n    print(0)\n  else:\n    s.sort()\n    for k in range(N):\n      if s[k]%10 != 0:\n        print(S-s[k])\n        break"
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
