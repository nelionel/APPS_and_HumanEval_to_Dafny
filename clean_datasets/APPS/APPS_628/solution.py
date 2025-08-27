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
        _SRC = "#!/usr/bin/env python3\n\n[n, k] = list(map(int, input().strip().split()))\nais = list(map(int, input().strip().split()))\niais = [0 for _ in range(n + 1)]\nfor i in range(n):\n\tiais[i + 1] = iais[i] + ais[i]\n\ndef calc(k, split):\n\tres = 0\n\tfor i in range(k):\n\t\tres &= iais[split[i + 1]] - iais[split[i]]\n\treturn res\n\ndef check_mask(mask):\n\tdp = [[False for j in range(n + 1)] for i in range(k + 1)]\n\n\tfor j in range(1, n - k + 1 + 1):\n\t\tdp[1][j] = (iais[j] & mask == mask)\n\tif not any(dp[1]):\n\t\treturn False\n\n\tfor i in range(2, k + 1):\n\t\tfor j in range(i, n - (k - i) + 1):\n\t\t\tdp[i][j] = any(dp[i - 1][r] and ((iais[j] - iais[r]) & mask == mask) for r in range(i - 1, j - 1 + 1))\n\t\tif not any(dp[i]):\n\t\t\treturn False\n\n\treturn dp[k][n]\n\n\nmask = 0\nfor i in range(55, -1, -1):\n\tif check_mask(mask | (1 << i)):\n\t\tmask |= 1 << i\n\nprint (mask)\n\n"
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
