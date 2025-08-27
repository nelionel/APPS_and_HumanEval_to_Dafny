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
        _SRC = "n, x = list(map(int, input().split()))\na = list(map(int, input().split()))\nb = [0] * 1000000\nans = 0\ngo = False\n\nfor i in a:\n    b[i] += 1\n    if b[i] > 1:\n        go = True\n\nif go:\n    print(ans)\nelse:\n    for i in a:\n        b[i] -= 1\n        if b[i & x] + 1 > 1:\n            go = True\n            ans = 1\n            break\n        \n        b[i] += 1\n    \n    if go:\n        print(ans)\n    else:\n        c = [i & x for i in a]\n        b = [0] * 1000000\n        for i in c:\n            b[i] += 1\n            if (b[i] > 1):\n                ans = 2\n                go = True\n                break\n        if go:\n            print(ans)\n        else:\n            print(-1)\n"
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
