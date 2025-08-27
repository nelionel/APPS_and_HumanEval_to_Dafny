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
        _SRC = "def main():\n    n, a, z = int(input()), 0, 10 ** 10\n    b, *cc = list(map(int, input().split()))\n    dp = [(0, z, z), (z, 0, z), *[(z, z, z)] * ((n - 1) // 2)]\n    for i, c in enumerate(cc, 1):\n        u, v, w = dp[i // 2 + 1]\n        dz = max(0, c - b + 1)\n        du = max(0, b - c + 1)\n        dw = max(0, min(a - 1, b) - c + 1)\n        for j in range(i // 2, -1, -1):\n            x, y, z = u, v, w\n            u, v, w = dp[j]\n            dp[j + 1] = (x if x < z else z, min(u + du, w + dw), y + dz)\n        a, b = b, c\n    print(' '.join(map(str, list(map(min, dp[1:])))))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
