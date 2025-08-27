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
        _SRC = "import sys\nreadline = sys.stdin.readline\n\nMOD = 998244353\nN = int(readline())\nwants = [tuple(map(int, readline().split()))[1:] for _ in range(N)]\n\nQ = [0]*(10**6+1)\nP = [0]*(10**6+1)\n\nfor i in range(N):\n    k = len(wants[i])\n    kinv = pow(k, MOD-2, MOD)\n    for w in wants[i]:\n        P[w] += 1\n        Q[w] = (Q[w] + kinv)%MOD\n\nres = 0\nfor i in range(10**6+1):\n    res = (res+P[i]*Q[i])%MOD\n\nprint(pow(N**2, MOD-2, MOD)*res%MOD)"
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
