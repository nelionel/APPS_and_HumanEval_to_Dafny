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
        _SRC = "MOD = 1000000007\n\n\ndef f(n, cnt):\n    \"\"\"\n    n! / (n - cnt)!\n    \"\"\"\n    ans = 1\n    for _ in range(cnt):\n        ans = (ans * n) % MOD\n        n -= 1\n    return ans\n\n\ndef main():\n    n, x, pos = list(map(int, input().split()))\n    chk1 = 0\n    chk_r = 0\n    left = 0\n    right = n\n    while left < right:\n        middle = (left + right) // 2\n        if middle <= pos:\n            if middle < pos:\n                chk1 += 1\n            left = middle + 1\n        else:\n            chk_r += 1\n            right = middle\n    if chk1 > x - 1 or chk_r > n - x:\n        print(0)\n    else:\n        # (x - 1)! / (x - 1 - chk1)! * (n - x)! / (n - x - chk_r)! * (n - chk1 - chk_r - 1)!\n        rest = n - chk1 - chk_r - 1\n        print(f(x - 1, chk1) * f(n - x, chk_r) * f(rest, rest) % MOD)\n\n\nmain()\n"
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
