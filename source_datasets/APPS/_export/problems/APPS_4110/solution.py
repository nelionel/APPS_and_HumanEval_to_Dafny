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
        _SRC = "import sys\nsys.setrecursionlimit(10 ** 6)\n\nD,G=map(int,input().split())\np=[]\nc=[]\nfor i in range(D):\n  a,b=map(int,input().split())\n  p += [a]\n  c += [b]\n\ndef solve(bit):\n  if bit >= (1<<D):\n    return 1000\n  p_sum=0\n  num=0\n  for i in range(D):\n    if bit & (1<<i):\n      p_sum += c[i] + p[i] * 100*(i+1)\n      num += p[i]\n  if p_sum >= G:\n    return min(num,solve(bit+1))\n  else:\n    for i in reversed(range(D)):\n      if bit & 1<<i:\n        continue\n      for j in range(p[i]):\n        if p_sum >= G:\n          break\n        p_sum += 100*(i+1)\n        num += 1\n      else:\n        return solve(bit+1)\n    return min(num,solve(bit+1))\n\nprint(solve(0))"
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
