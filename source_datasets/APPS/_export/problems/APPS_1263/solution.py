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
        _SRC = "k = int(input().split()[1])\na = [int(s) for s in input().split()]\nb = [int(s) for s in input().split()]\nambk = [(a[i], a[i] - b[i]*k) for i in range(len(a))]\nambk.sort(key=lambda a:-a[1])\n\nts = [0]*(100*100)\nkeys = [0]\natras = list(range(100*100 -1, -1, -1))\nadelante = list(range(100*100))\nfor i in range(len(a)):\n  for j in ( atras if ambk[i][1] >= 0 else adelante ):\n    if ts[j] > 0 or j == 0:\n      if j + ambk[i][1] >= 0:\n        ts[j+ambk[i][1]] = max(ts[j+ambk[i][1]], ts[j] + ambk[i][0])\n\nprint(\"-1\" if ts[0] == 0 else str(ts[0]))\n"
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
