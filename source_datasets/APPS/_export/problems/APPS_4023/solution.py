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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\nb = [[a[0], 1]]\nfl = False\nfor i in range(1, n):\n    if fl:\n        break\n    if a[i] == b[-1][0]:\n        b[-1][1] += 1\n    elif a[i] < b[-1][0]:\n        b.append([a[i], 1])\n    else:\n        while len(b) != 0 and a[i] > b[-1][0]:\n            if b[-1][1] % 2 != 0:\n                print(\"NO\")\n                fl = True\n                break\n            b.pop()\n        if len(b) == 0 or a[i] < b[-1][0]:\n            b.append([a[i], 1])\n        else:\n            b[-1][1] += 1\nif not fl:\n    i = len(b) - 1\n    while i != 0:\n        if b[i][1] % 2 != 0:\n            fl = True\n            break\n        i -= 1\n    if fl:\n        print(\"NO\")\n    else:\n        print(\"YES\")\n                             \n"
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
