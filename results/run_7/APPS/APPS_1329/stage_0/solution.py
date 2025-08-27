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
        _SRC = "import sys\nfrom collections import defaultdict\n\ndef solve():\n    input = sys.stdin.readline\n    N = int(input())\n    primes = defaultdict(int)\n    ans = 0\n    for i in range(1, N + 1):\n        k = i\n        for j in range(2, i+1):\n            if j ** 2 > i: break\n            if k % j == 0:\n                while k % j == 0:\n                    primes[j] += 1\n                    k //= j\n        if k > 1: primes[k] += 1\n    P = []\n    for key in primes: P.append(primes[key])\n    pn = len(P)\n\n    for i in range(pn):\n        if P[i] >= 74: ans += 1\n        if P[i] >= 24:\n            for j in range(pn):\n                if P[j] >= 2 and j != i: ans += 1\n        if P[i] >= 14:\n            for j in range(pn):\n                if P[j] >= 4 and j != i: ans += 1\n        if P[i] >= 4:\n            for j in range(i+1, pn):\n                if P[j] >= 4:\n                    for k in range(pn):\n                        if P[k] >= 2 and k != i and k != j: ans += 1\n    print(ans)\n    #print(primes)\n    #print(P)\n\n    return 0\n\ndef __starting_point():\n    solve()\n__starting_point()"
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
