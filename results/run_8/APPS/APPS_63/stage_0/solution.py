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
        _SRC = "def gcd(a,b):\n  if a == 0:\n    return b\n  return gcd(b%a,a)\n\nn,k = [int(x) for x in input().split()]\na = [gcd(int(x),k) for x in input().split()]\n\nif k == 1:\n  print(((n+1)*(n+2))//2-n-1)\nelse:\n  s = 0\n  e = 0\n  total = ((n+1)*(n+2))//2-1-n\n  #print(total)\n  #extra = {}\n  c = 1\n  \n  while e < n:\n    flag = False\n    while c%k != 0 and e < n:\n      total -= e-s\n      c *= a[e]\n      e += 1\n    while c%k == 0 and s < e:\n      c //= a[s]\n      s += 1\n  total -= e-s\n  print(total)\n"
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
