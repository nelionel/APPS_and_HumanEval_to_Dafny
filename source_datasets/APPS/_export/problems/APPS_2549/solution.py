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
        _SRC = "import sys,bisect\ninput = sys.stdin.readline\n\nMOD = 998244353\ndef frac(a,b):\n    inv = pow(b, MOD - 2, MOD)\n    return (a * inv) % MOD\n\nn, m = list(map(int, input().split()))\nd = list(map(int, input().split()))\nd.sort()\ntot = sum(d)\n\npref = [0]\nfor v in d:\n    pref.append(pref[-1] + v)\n\nout = [0] * m\nfor _ in range(m):\n    a, b = list(map(int, input().split()))\n    ind = bisect.bisect_left(d, b)\n    sum_before = pref[ind]\n    rest = tot - pref[ind]\n\n    if a <= (n - ind):\n        out[_] += sum_before * frac(n - ind - a + 1 ,n - ind + 1)\n        out[_] += rest * frac(n - ind - a ,n - ind)\n        out[_] %= MOD\nprint('\\n'.join(map(str,out)))\n"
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
