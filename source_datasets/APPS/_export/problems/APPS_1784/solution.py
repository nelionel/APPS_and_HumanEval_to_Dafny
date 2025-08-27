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
        _SRC = "n, k = map(int, input().split())\narr = [int(i) for i in input().split()]\nres = [[] for i in range(n)]\nc = 0\nwhile True:\n    z = 0\n    for i in arr:\n        if i > 0:\n            z += 1\n    if z == 0:\n        break\n    if z == n:\n        for i in range(n):\n            arr[i] -= 1\n            res[i].append(1)\n    else:\n        c += 1\n        if c > k:\n            break\n        for i, j in enumerate(arr):\n            if j > 0:\n                arr[i] -= 1\n                res[i].append(c)\nif c > k:\n    print('NO')\nelse:\n    print('YES')\n    for i in res:\n        for j in i:\n            print(j, end = ' ')\n        print()"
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
