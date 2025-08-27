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
        _SRC = "#!/usr/bin/env python3\n\nfrom math import sqrt\n\nprimes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,\n\t\t\t101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193,\n\t\t\t197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307,\n\t\t\t311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421,\n\t\t\t431, 433, 439, 443, 449, 457, 461, 463] \n\npsq = [p*p for p in primes]\n\n\ndef sqfree(x):\n\tif x == 0:\n\t\treturn x\n\ty = 1\n\tfor p, pp in zip(primes, psq):\n\t\twhile x % pp == 0:\n\t\t\tx //= pp\n\t\tif x % p == 0:\n\t\t\tx //= p\n\t\t\ty *= p\n\t\tif abs(x) < p:\n\t\t\tbreak\n\tif int(sqrt(abs(x)))**2 == abs(x):\n\t\treturn (y if x > 0 else -y)\n\telse:\n\t\treturn x * y\n\nn = int(input().strip())\nais = list(map(int, input().strip().split()))\nbis = list(map(sqfree, ais))\n\n\nprev = [-1 for i in range(n)]\nlast = {}\n\n\nfor i, b in enumerate(bis):\n\tif b in last:\n\t\tprev[i] = last[b]\n\tlast[b] = i\n\t\nres = [0 for i in range(n)]\t\nfor l in range(n):\n\tcnt = 0\n\tfor r in range(l, n):\n\t\tif bis[r] != 0 and prev[r] < l:\n\t\t\tcnt += 1\n\t\tres[max(cnt - 1, 0)] += 1\n\n\nprint(' '.join(map(str, res)))\n"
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
