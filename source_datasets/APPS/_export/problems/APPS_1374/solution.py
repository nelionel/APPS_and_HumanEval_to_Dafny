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
        _SRC = "def main():\n    N, *A = list(map(int, open(0).read().split()))\n\n    B = sorted(A)\n    l, r = 0, N\n    m, c = N // 2, N * (N + 1) // 2\n\n    def check(x):\n        b, r, y = N, 0, 0\n        D = [0] * (2 * N + 1)\n        for a in A:\n            D[b] += 1\n            if a < x:\n                r += D[b]\n                b += 1\n            else:\n                b -= 1\n                r -= D[b]\n            y += r\n        return y\n\n    while True:\n        if check(B[m]) <= c // 2:\n            if m == N - 1 or check(B[m + 1]) > c // 2:\n                break\n            l, m = m, (m + r) // 2\n        else:\n            m, r = (m + l) // 2, m + 1\n\n    print((B[m]))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
