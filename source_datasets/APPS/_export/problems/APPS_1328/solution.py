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
        _SRC = "def main():\n\tn, ma, mb, *L = list(map(int, open(0).read().split()))\n\tM = 1 << 30\n\tdp = [[M] * 420 for _ in range(420)]\n\tdp[0][0] = 0\n\tua = ub = 15\n\tfor a, b, c in zip(*[iter(L)] * 3):\n\t\tfor i in range(ua, -1, -1):\n\t\t\tfor j in range(ub, -1, -1):\n\t\t\t\tt = dp[i][j] + c\n\t\t\t\tif dp[i + a][j + b] > t:\n\t\t\t\t\tdp[i + a][j + b] = t\n\t\t\t\t\tif ua < i + a:\n\t\t\t\t\t\tua = i + a\n\t\t\t\t\tif ub < j + b:\n\t\t\t\t\t\tub = j + b\n\tans = M\n\t_ma, _mb = ma, mb\n\twhile _ma < 410 > _mb:\n\t\tans = min(ans, dp[_ma][_mb])\n\t\t_ma += ma\n\t\t_mb += mb\n\tprint((ans if ans < M else -1))\n\n\ndef __starting_point():\n\tmain()\n\n__starting_point()"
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
