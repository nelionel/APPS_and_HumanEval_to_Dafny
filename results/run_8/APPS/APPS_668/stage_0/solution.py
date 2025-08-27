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
        _SRC = "n = int(input())\narr = [[i,int(c)] for i, c in enumerate(input().strip().split(' '))]\np = arr[0]\narr = arr[1:]\narr.sort(key=lambda i: i[1], reverse=True)\ncount = p[1]\ni = 0\ncheck = True\nwhile i < len(arr):\n  if count == 0:\n    print(-1)\n    check = False\n    break\n  count += arr[i][1]\n  count -= 1\n  i += 1\nif check:\n  ar = []\n  count = 0\n  cur = p\n  stock, stock_n = [], 0\n  i = 0\n  while i < len(arr):\n    ar.append([cur[0]+1, arr[i][0]+1])\n    count += 1\n    stock.append(arr[i])\n    cur[1] -= 1\n    if cur[1] == 0:\n      cur = stock[stock_n]\n      stock_n += 1\n    i += 1\n  print(count)\n  for i in ar:\n    print(i[0], i[1])"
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
