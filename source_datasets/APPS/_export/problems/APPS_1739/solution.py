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
        _SRC = "n, x = map(int, input().split())\na = [int(x) for x in input().split()]\ndef solve(a, s):\n  #print (a)\n  a.append((-1, 0))\n  a.sort()\n  b = []\n  for i in range(1, len(a)):\n    if a[i][0] != a[i-1][0]:\n      b.append(a[i])\n    else:\n      b[-1] = (a[i][0], b[-1][1] + a[i][1])\n  for i in range(len(b)):\n    t = b[i][1]\n    cnt = 0\n    while t%x == 0:\n      t //= x\n      cnt += 1\n    b[i] = (b[i][0] + cnt, t)\n  #print (b)\n  z = min(min(b)[0], s)\n  if z == 0:\n    return 0\n  return z + solve([(x[0]-z, x[1]) for x in b], s-z)\ns = sum(a)\nprint(pow(x, solve([(s-x, 1) for x in a], s), 10**9+7))"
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
