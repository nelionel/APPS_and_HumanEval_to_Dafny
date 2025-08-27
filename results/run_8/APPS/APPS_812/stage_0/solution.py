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
        _SRC = "import sys \nfrom collections import defaultdict\ninput = lambda : sys.stdin.readline().strip()\nwrite = lambda x: sys.stdout.write(x)\n\nn = int(input())\narr = sorted([(j, i + 1) for i, j in enumerate(map(int, input().split()))])\n\nif n <= 3:\n  print(arr[0][1])\n  return\n\n\na1, a2, a3 = arr[0][0], arr[1][0], arr[2][0]\nc1, c2, c3 = a3 - a2, a3 - a1, a2 - a1\n\nflag = True\nx = a2\nfor i in range(n):\n  if i == 0:\n    continue \n  if arr[i][0] != x:\n    flag = False \n    break\n  else:\n    x += c1\n\nif flag:\n  print(arr[0][1])\n  return\n\nflag = True\nx = a1\nfor i in range(n):\n  if i == 1:\n    continue \n  if arr[i][0] != x:\n    flag = False \n    break\n  else:\n    x += c2\n\nif flag:\n  print(arr[1][1])\n  return\n\n\nflag = []\nx = a1\nfor i in range(n): \n  if arr[i][0] != x:\n    flag.append(arr[i]) \n  else:\n    x += c3\n\nif len(flag) >= 2:\n  print(-1)\nelse:\n  print(flag[0][1])"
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
