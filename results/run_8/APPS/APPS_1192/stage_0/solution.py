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
        _SRC = "def main():\n    def rec(k):\n        nonlocal S, N\n        if k == 0:\n            for l in range(n):\n                for r in range(l + 1, n):\n                    if per[l] > per[r]:\n                        S += 1\n            N += 1\n            return\n        for l in range(n):\n            for r in range(l + 1, n + 1):\n                per[l: r] = reversed(per[l: r])\n                rec(k - 1)\n                per[l: r] = reversed(per[l: r])\n    \n    n, k = [int(i) for i in input().split()]\n    per = [int(i) for i in input().split()]\n    \n    S = N = 0\n    rec(k)\n    print(S / N)\n    \n\nmain()\n"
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
