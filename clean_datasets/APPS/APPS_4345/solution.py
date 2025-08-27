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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\ninf = 10 ** 6\ninc = [inf for i in range(0, n + 1)]\ndec = [-inf for i in range(0, n + 1)]\ntrinc = [-1 for i in range(0, n + 1)]\ntrdec = [-1 for i in range(0, n + 1)]\ninc[0] = -inf\ndec[0] = inf\n#inc means last dec was in i and we want minimize last inc\nfor i in range(0, n - 1):\n    if a[i + 1] < a[i]:\n        if inc[i + 1] > inc[i]:\n            inc[i + 1] = inc[i]\n            trinc[i + 1] = 1\n    if a[i + 1] > a[i]:\n        if dec[i + 1] < dec[i]:\n            dec[i + 1] = dec[i]\n            trdec[i + 1] = 1\n    if a[i + 1] > inc[i]:\n        if dec[i + 1] < a[i]:\n            dec[i + 1] = a[i]\n            trdec[i + 1] = 0\n    if a[i + 1] < dec[i]:\n        if inc[i + 1] > a[i]:\n            inc[i + 1] = a[i]\n            trinc[i + 1] = 0\nif inc[n - 1] == inf and dec[n - 1] == -inf:\n    print(\"NO\")\n    return\nnow_inc = False\nans = [0 for i in range(0, n)]\nif inc[n - 1] != inf:\n    now_inc = True\nfor i in range(n - 1, -1, -1):\n    if now_inc:\n        ans[i] = 1\n        if trinc[i] == 0:\n            now_inc = False\n    else:\n        ans[i] = 0\n        if trdec[i] == 0:\n            now_inc = True\nprint(\"YES\")\nprint(\" \".join(str(x) for x in ans))\n"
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
