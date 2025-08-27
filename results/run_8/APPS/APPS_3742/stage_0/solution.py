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
        _SRC = "import sys\nreadline = sys.stdin.readline\n\nN = int(readline())\nS = list(map(int, readline().split()))\nS = [0 if s == 0 else 1 if s & 1 else -1 for s in S]\n\nodd = -(-N//2)\neven = N//2\nfor s in S:\n    if s:\n        if s == 1:\n            odd -= 1\n        else:\n            even -= 1\n\ninf = 10**9\ndpe = [[inf]*(odd+1) for _ in range(even+1)]\ndpo = [[inf]*(odd+1) for _ in range(even+1)]\ndpe[0][0] = 0\ndpo[0][0] = 0\n\nfor i in range(N):\n    dp2e = [[inf]*(odd+1) for _ in range(even+1)]\n    dp2o = [[inf]*(odd+1) for _ in range(even+1)]\n    s = S[i]\n    for e in range(even+1):\n        for o in range(odd+1):\n            if s == 1:\n                dp2o[e][o] = min(dp2o[e][o], dpo[e][o], 1+dpe[e][o])\n            elif s == -1:\n                dp2e[e][o] = min(dp2e[e][o], dpe[e][o], 1+dpo[e][o])\n            else:\n                if o < odd:\n                    dp2o[e][o+1] = min(dp2o[e][o+1], dpo[e][o], 1+dpe[e][o])\n                if e < even:\n                    dp2e[e+1][o] = min(dp2e[e+1][o], dpe[e][o], 1+dpo[e][o])\n    dpe = [d[:] for d in dp2e]\n    dpo = [d[:] for d in dp2o]\n\nprint(min(dpe[even][odd], dpo[even][odd]))"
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
