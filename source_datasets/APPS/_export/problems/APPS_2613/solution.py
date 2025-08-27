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
        _SRC = "def solve():\n    n, k, z = map(int,input().split())\n    lst = list(map(int,input().split()))\n    maxsum = 0\n    for zz in range(z+1):\n        sum = lst[0]\n        maxn = lst[0] + lst[1]\n        if k-zz * 2 < 0:\n            break\n        for i in range(k-zz * 2):\n            if i + 2 < n:\n                maxn = max(maxn, lst[i+1] + lst[i+2])\n            sum += lst[i+1]\n        sum += maxn * zz\n        maxsum = max(maxsum,sum)\n    print(maxsum)\nfor i in range(int(input())):\n    solve()"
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
