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
        _SRC = "import sys\nimport math\nfrom collections import defaultdict\nfrom collections import deque\nfrom itertools import combinations\nfrom itertools import permutations\ninput = lambda : sys.stdin.readline().rstrip()\nread = lambda : list(map(int, input().split()))\ndef write(*args, sep=\"\\n\"):\n  for i in args:\n    sys.stdout.write(\"{}{}\".format(i, sep))\nINF = float('inf')\nMOD = int(1e9 + 7)\n\nfor _ in range(int(input())):\n  n = int(input())\n  a = list(read())\n  b = list(read())\n\n  arr = []\n  for i in range(n):\n    if a[i] != b[i]:\n      arr.append((i, b[i] - a[i]))\n\n  \n  flag = True \n  s = []\n  for i, j in arr:\n    if j <= 0:\n      flag = False\n      break \n    s.append(j)\n  \n  for i in range(1, len(arr)):\n    if arr[i][0] != arr[i-1][0] + 1:\n      flag = False \n      break \n  \n  if len(set(s)) >= 2:\n    flag = False \n\n  if flag:\n    print(\"YES\")\n  else:\n    print(\"NO\")\n  \n"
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
