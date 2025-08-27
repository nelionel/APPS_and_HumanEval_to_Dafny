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
        _SRC = "from operator  import mul\nfrom functools import reduce\n\ndef cmb(n, r, p):\n    if (r < 0) or (n < r):\n        return 0\n    r = min(r, n - r)\n    return fact[n] * factinv[r] * factinv[n-r] % p\n\np = 10 ** 9 + 7\nN = 10 ** 6\nfact    = [1, 1]  # fact[n] = (n! mod p)\nfactinv = [1, 1]  # factinv[n] = ((n!)^(-1) mod p)\ninv     = [0, 1]\n\nfor i in range(2, N + 1):\n    fact.append((fact[-1] * i) % p)\n    inv.append((-inv[p % i] * (p // i)) % p)\n    factinv.append((factinv[-1] * inv[-1]) % p)\n\n#kari1 = '2 3 1 1'                   #2\n#kari1 = '10 7 3 4'                  #3570\n#kari1 = '100000 100000 99999 99999' #1\n#kari1 = '100000 100000 44444 55555' #738162020\n\n\"\"\"\nin1 = kari1.split()\n\"\"\"\nin1 = input().split()\n\nH = int(in1[0])\nW = int(in1[1])\nA = int(in1[2])\nB = int(in1[3])\n\nallCNT = 0\nfor idx1 in range(W - B):\n    beforeCNT = cmb(H - A + B - 1 + idx1, H - A - 1, p)\n    afterCNT  = cmb(W + A - B - 2 - idx1, A - 1, p)\n    allCNT    = (allCNT + (beforeCNT * afterCNT) % p) % p\n\nprint(allCNT)\n"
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
