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
        _SRC = "from collections import deque\nN = int(input())\nA = [list([int(x)-1 for x in input().split()])[::-1] for _ in range(N)]\nq = deque([])\n\n# \u9078\u624bi\u304c\u8a66\u5408\u304c\u3067\u304d\u308b\u304b\u3092\u30c1\u30a7\u30c3\u30af\u3057\u3066\u3001\u3067\u304d\u308b\u306a\u3089\u3070\u30ad\u30e5\u30fc\u306b\u5165\u308c\u308b\ndef check(i, q):\n  if len(A[i]) == 0:\n    return\n  j = A[i][-1]\n  if len(A[j]) == 0:\n    return\n  if A[j][-1] == i:\n    if i > j:\n      i, j = j, i\n    q.append((i, j))\n  return \n\nfor i in range(N):\n  check(i, q)\n\nday = 0\nwhile q:\n  day += 1\n  q = set(sorted(q))\n  prev = deque([])\n  prev, q = q, prev\n  for i, j in prev:\n    A[i].pop(-1)\n    A[j].pop(-1)\n  for i, j in prev:\n    check(i, q)\n    check(j, q)\n  \nfor i in range(N):\n  if len(A[i]) != 0:\n    print((-1))\n    return\n\nprint(day)\n\n"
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
