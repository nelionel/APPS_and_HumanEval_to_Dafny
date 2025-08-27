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
        _SRC = "def sqrt(n):\n    return n**.5\n\ndef pfs(n):\n    A = []\n    while n % 2 == 0:\n        A += [2]\n        n //= 2\n    return A + pfs_dummy(n, 3)\ndef pfs_dummy(n, start):\n    if n == 1: return []\n    A = []\n    for k in range(start, int(sqrt(n)+1), 2):\n        if n % k == 0:\n            while n % k == 0:\n                A.append(k)\n                n //= k\n            return A + pfs_dummy(n, k+2)\n    if len(A) == 0: return [n]\n\ndef gcd(a, b):\n    if a > b:\n        return gcd(b, a)\n    if a == 0:\n        return b\n    if b == 0:\n        return a\n    return gcd(b % a, a)\n\n\ns = input()\nx = int(s.split()[0])\ny = int(s.split()[1])\n\nd = gcd(x, y)\nx //= d\ny //= d\n\narr = pfs(x)\nans = 0\n\nwhile y > 0:\n    if x == 1:\n        ans += y\n        y = 0\n        \n    else:\n        maxcand = -1\n        for p in set(arr):\n            maxcand = max(maxcand, y - (y % p))\n        ans += (y - maxcand)\n        y = maxcand\n        e = gcd(x, y)\n        x //= e\n        y //= e\n        arr1 = pfs(e)\n        for pf in arr1:\n            arr.remove(pf)\n\nprint(ans)\n"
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
