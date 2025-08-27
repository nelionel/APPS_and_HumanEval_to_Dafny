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
        _SRC = "for _ in range(int(input())):\n    n, m = list(map(int, input().split()))\n    arr = [list(map(int, input().split())) for _ in range(n)]\n    res = 0\n    for i in range(n//2):\n        for j in range(m//2):\n            a = [arr[i][j], arr[n-i-1][j], arr[i][m-j-1], arr[n-i-1][m-j-1]]\n            a.sort()\n            res += (a[1]-a[0]) + (a[2]-a[1]) + (a[3]-a[1])\n    if n%2 == 1:\n        i = n//2\n        for j in range(m//2):\n            res += abs(arr[i][j] - arr[i][m-j-1])\n    if m%2 == 1:\n        j = m//2\n        for i in range(n//2):\n            res += abs(arr[i][j] - arr[n-i-1][j])\n    print(res)\n"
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
