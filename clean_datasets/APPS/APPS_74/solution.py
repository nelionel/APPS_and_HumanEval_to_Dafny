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
        _SRC = "def primes2(limit):\n    if limit < 2: return []\n    if limit < 3: return [2]\n    lmtbf = (limit - 3) // 2\n    buf = [True] * (lmtbf + 1)\n    for i in range((int(limit ** 0.5) - 3) // 2 + 1):\n        if buf[i]:\n            p = i + i + 3\n            s = p * (i + 1) + i\n            buf[s::p] = [False] * ((lmtbf - s) // p + 1)\n    return [2] + [i + i + 3 for i, v in enumerate(buf) if v]\n\nn = int(input())\nps = primes2(int(n**0.5) + 1)\n\ndef solve(n):\n    if is_prime(n):\n        return [n]\n    for m in range(n - 2, n//3 - 1, -1):\n        if is_prime(m):\n            r = n - m\n            if is_prime(r):\n                return [m, r]\n            for s in range(r - 2, r//2 - 1, -1):\n                if is_prime(s) and is_prime(r - s):\n                    return [m, s, r - s]\n\ndef is_prime(n):\n    sqrt_n = int(n ** 0.5)\n    for p in ps:\n        if n == p:\n            return True\n        if n % p == 0:\n            return False\n        if p > sqrt_n:\n            return True\n    return True\n\n\nans = solve(n)\nprint(len(ans))\nprint(*ans)"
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
