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
        _SRC = "import os, sys\n\n# zeilen = [l.strip() for l in sys.stdin.readlines()]\n\nq = int(sys.stdin.readline().strip())\n\n\n\nfor _ in range(q):\n  a, b = list(map(int, sys.stdin.readline().strip().split()))\n  word = sys.stdin.readline().strip()\n  gaps = sorted([len(gap) for gap in word.split('X') if len(gap)>= b])\n  if len(gaps) == 0:\n    print('NO')\n  elif gaps[0] < a:\n    print('NO')\n  elif len(gaps) > 1 and gaps[-2] >= 2*b:\n    print('NO')\n  elif gaps[-1] < 2*b: # no problematic, need only count\n    print('YES' if (len(gaps) % 2) else 'NO')\n  else: # exactly one problematic gap\n    p = gaps[-1]\n    if (len(gaps) % 2): # A tries to make this gap into zero or two\n      if p <= (a + 2*b - 2): # short enough for 0\n        print('YES')\n      elif p < 3*a: # we have to try two\n        print('NO') # not long enough\n      elif p > (a + 4*b - 2): # too long\n        print('NO')\n      else:\n        print('YES')\n    else: # A tries to make this gap into one\n      if p < 2*a: # too short\n        print('NO')\n      elif p > (a + 3*b - 2):# too long\n        print('NO')\n      else:\n        print('YES')\n\n"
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
