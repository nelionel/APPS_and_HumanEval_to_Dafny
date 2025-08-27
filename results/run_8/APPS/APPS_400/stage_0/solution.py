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
        _SRC = "import sys\n\ndef solve():\n    n,k, = rv()\n    a, = rl(1)\n    res = 0\n    count = [0] * 10\n    for i in range(n):\n        if a[i] < 100:\n            count[10 - (a[i] % 10) - 1] += 1\n        res += a[i] // 10\n    for i in range(10):\n        while count[i] > 0 and k >= i + 1:\n            res += 1\n            count[i] -= 1\n            k -= i + 1\n    already = res * 10\n    possible = n * 100\n    diff = possible - already\n    if diff > 0:\n        actual = min(diff, k)\n        res += actual // 10\n    print(res)\n\n\n\n\n\n\ndef prt(l): return print(' '.join(map(str, l)))\ndef rs(): return map(str, input().split())\ndef rv(): return map(int, input().split())\ndef rl(n): return [list(map(int, input().split())) for _ in range(n)]  \nif sys.hexversion == 50594544 : sys.stdin = open(\"test.txt\")\nsolve()"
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
