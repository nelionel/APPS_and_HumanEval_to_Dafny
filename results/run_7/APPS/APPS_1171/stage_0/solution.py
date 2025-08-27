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
        _SRC = "n, k = map(int, input().split())\nv = list(map(int, input().split()))\nreverse_v = v[::-1]\nlst = [0] * (k + 1)\nleft = [[]]\nright = [[]]\nfor i in range(1, n+1):\n  left.append(v[:i])\n  right.append(reverse_v[:i])\n\nfor cnt in range(1, k+1):\n  rest = k - cnt\n  total = 0\n  if cnt <= n:\n    for j in range(cnt+1):\n      lst_j = left[j] + right[cnt-j]\n      lst_j.sort()\n      l = cnt\n      for idx in range(cnt):\n        if lst_j[idx] >= 0:\n          l = idx\n          break\n      if l == cnt:\n        value = 0\n      else:\n        flg = min(l, rest)\n        value = sum(lst_j[flg:])\n      if value > total:\n        total = value\n    lst[cnt] = total\n\nans = max(lst)\nprint(ans)"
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
