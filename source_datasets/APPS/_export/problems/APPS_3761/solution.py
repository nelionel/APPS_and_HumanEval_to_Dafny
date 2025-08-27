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
        _SRC = "import sys\nsys.setrecursionlimit(8001)\ns = input()\nX, Y = map(int, input().split())\nS = list(map(len, s.split('T')))\nN = len(S)\n# if N == 1:\n#   print(['No', 'Yes'][X == S[0] and Y == 0])\n#   return\n# elif N == 2:\n#   print(['No', 'Yes'][X == S[0] and abs(Y) == S[1]])\n#   return\n\nx = S[0]\ny = 0\nxmoves = S[2::2]\nxmoves.sort()\nxmoves.reverse()\nymoves = S[1::2]\nymoves.sort()\nymoves.reverse()\n\ndef process(a, l, i, v, d, memo, r):\n  if (i,v) in memo:\n    return False\n  if l == i:\n    return v == d\n  ab = abs(d-v)\n  if ab > r:\n    ret = False\n  elif a == r:\n    ret = True\n  else:\n    ret = process(a, l, i+1, v+a[i], d, memo, r-a[i]) or process(a, l, i+1, v-a[i], d, memo, r-a[i])\n  memo[(i,v)] = ret\n  return ret\n\nif process(xmoves, len(xmoves), 0, x, X, {}, sum(xmoves)) and process(ymoves, len(ymoves), 0, y, Y, {}, sum(ymoves)):\n  print('Yes')\nelse:\n  print('No')"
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
