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
        _SRC = "f0 = 'What are you doing at the end of the world? Are you busy? Will you save us?'\nft1, ft2, ft3 = 'What are you doing while sending \"', '\"? Are you busy? Will you send \"', '\"?'\n\nflen = [2 * 10 ** 18] * (10 ** 5 + 1)\nflen[0] = len(f0)\nfor i in range(1, 56):\n    flen[i] = len(ft1) + len(ft2) + len(ft3) + 2 * flen[i-1]\n\ndef ans(n, k):\n    while True:\n        if n == 0:\n            return f0[k]\n        if k < len(ft1):\n            return ft1[k]\n        k -= len(ft1)\n        if k < flen[n-1]:\n            n -= 1\n            continue\n        k -= flen[n-1]\n        if k < len(ft2):\n            return ft2[k]\n        k -= len(ft2)\n        if k < flen[n-1]:\n            n -= 1\n            continue\n        k -= flen[n-1]\n        return ft3[k]\n\nq = int(input())\na = ''\nfor _ in range(q):\n    n, k = list(map(int, input().split()))\n    k -= 1\n    if k >= flen[n]:\n        a += '.'\n        continue\n    a += ans(n, k)\nprint(a)\n"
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
