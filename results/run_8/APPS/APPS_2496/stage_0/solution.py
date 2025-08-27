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
        _SRC = "from math import gcd\n\nN = int(input())\nnum_lis = list(map(int, input().split()))\nc = True\n\ndef osa_k(max_num):\n  lis = [i for i in range(max_num+1)]\n  p = 2\n  while p**2 <= max_num:\n    if lis[p] == p:\n      for q in range(2*p, max_num+1, p):\n        if lis[q] == q:\n          lis[q] = p\n    p += 1\n  return lis\n\nhoge = 0\nfor i in num_lis:\n  hoge = gcd(hoge, i)\nif hoge > 1:\n  print(\"not coprime\")\n  return\n\nd_lis = osa_k(10**6+10)\ntmp = set()\nfor i in num_lis:\n  num = i\n  new_tmp = set()\n  while num > 1:\n    d = d_lis[num]\n    new_tmp.add(d)\n    num //= d\n  for j in new_tmp:\n    if j in tmp:\n      c = False\n      break\n    else:\n      tmp.add(j)\n  else:\n    continue\n  break\n\nif c:\n  print(\"pairwise coprime\")\nelse:\n  print(\"setwise coprime\")"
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
