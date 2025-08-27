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
        _SRC = "n = int(input())\narr = []\nfor i in range(n):\n    arr.append(list(input()))\nk = 1\nfor i in range(n):\n    for j in range(n):\n        if arr[i][j] == '#':\n            if i+2<=n-1 and j-1>=0 and j+1<=n-1:\n                if arr[i+1][j-1] == '#' and arr[i+1][j] == '#' and arr[i+1][j+1] == '#' and arr[i+2][j] == '#':\n                    arr[i+1][j-1] = '.'\n                    arr[i+1][j] = '.'\n                    arr[i+1][j+1] = '.'\n                    arr[i+2][j] = '.'\n                    arr[i][j] = '.'\n                else:\n                    k = 0\n                    break\n            else:\n                k = 0\n                break\nif k == 1:\n    print('YES')\nelse:\n    print('NO')"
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
