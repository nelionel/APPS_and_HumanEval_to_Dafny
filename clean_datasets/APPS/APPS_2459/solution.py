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
        _SRC = "# https://codeforces.com/contest/863/problem/D\n\n\nfrom sys import stdin, stdout\ninput = stdin.readline\nprint = stdout.write\n# solve the reversed problem\nn, q, m = map(int, input().split())\na = list(map(int, input().split()))\nops = [list(map(int, input().split())) for _ in range(q)]\nb = list(map(int, input().split()))\n\n\ndef solve(index, ops):\n    def _solve(index, op):\n        t, l, r = op\n        if index < l or index > r:\n            return index\n        if t == 1:\n            if index == l:\n                return r\n            else:\n                return index - 1\n        else:\n            return l + r - index\n\n    for op in ops[::-1]:\n        index = _solve(index, op)\n    return index\n\n\nb = list(map(lambda x: solve(x, ops), b))\nfor i in b:\n    print(str(a[i-1])+\" \")\n\n# Cartesian tree:\n# https://codeforces.com/contest/863/submission/30693678\n"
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
