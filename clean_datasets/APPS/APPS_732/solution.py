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
        _SRC = "#CF Round 150. Div II Prob. A - Dividing Orange\nimport sys\n\ndp = [[[-1 for j in range(3)] for i in range (1 << 10)] for k in range(11)]\n\nIn = sys.stdin\nn = In.readline().strip()\n\ndef go (idx, mask, equal):\n    if dp[idx][mask][equal] != -1:\n        return dp[idx][mask][equal]\n    if bin(mask).count(\"1\") > 2:\n        return 0\n    if idx == len(n):\n        return 1\n    res = 0\n    if idx == 0 or equal == 2:\n        res += go(idx + 1, mask, 2)\n    elif equal == 1 and int(n[idx]) == 0:\n        res += go(idx + 1, mask | 1, 1)\n    else:\n        res += go(idx + 1, mask | 1, 0)    \n    for i in range(1, 10):\n        if equal == 1 and i > int(n[idx]):\n            break\n        elif equal == 1 and i == int(n[idx]):\n            res += go(idx + 1, mask | (1 << i), 1)\n        else:\n            res += go(idx + 1, mask | (1 << i), 0)\n    dp[idx][mask][equal] = res\n    return res\n    \nprint(go(0, 0, 1)  - 1)"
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
