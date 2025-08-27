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
        _SRC = "T = int(input())\n\nfor t in range(T):\n  n = int(input())\n  s = 1\n  nxt = 2\n  x = [1]\n  while n > s:\n    diff = n-s\n    if diff <= nxt:\n      x.append(diff)\n      break\n    x.append(nxt)\n    s += nxt\n    nxt *= 2\n  x.sort()\n  ans = ''\n  for i in range(len(x)-1):\n    v = x[i+1]-x[i]\n    ans += str(v)+' '\n  print(len(x)-1)\n  print(ans[:-1])\n"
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
