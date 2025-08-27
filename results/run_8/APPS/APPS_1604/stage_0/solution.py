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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nMOD = 998244353\n\n\nMAX = 5 * 10 ** 5 + 5\n\nfact = [1]\nfor i in range(1, MAX + 1):\n    new = fact[-1] * i\n    fact.append(new % MOD)\n\ninvL = pow(fact[MAX],MOD-2,MOD)\nfactInv = [invL] * (MAX + 1)\nfor i in range(MAX - 1, -1, -1):\n    old = factInv[i + 1]\n    new = old * (i  + 1)\n    factInv[i] = new % MOD\n\ndef choose(a,b):\n    if a < b:\n        return 0\n    res = fact[a]\n    res *= factInv[b]\n    res %= MOD\n    res *= factInv[a - b]\n    res %= MOD\n    return res\n    \n\nn, k = list(map(int, input().split()))\nevents = []\nfor i in range(n):\n    s, e = list(map(int, input().split()))\n    events.append(2*s+0)\n    events.append(2*e+1)\n    \nevents.sort()\ncount = 0\nout = 0\nfor t in events:\n    if t&1== 0:\n        out += choose(count, k - 1)\n        count += 1\n        out %= MOD\n    else:\n        count -= 1\n\nprint(out)\n"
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
