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
        _SRC = "#!/usr/bin/env python3\ndef divmod(f, g):\n    assert g\n    h = 0\n    for i in reversed(list(range(f.bit_length() - g.bit_length() + 1))):\n        if f & (1 << (g.bit_length() + i - 1)):\n            f ^= g << i\n            h ^= 1 << i\n    return h, f\n\ndef gcd(f, g):\n    while g:\n        q, r = divmod(f, g)\n        f, g = g, r\n    return f\n\nimport functools\ndef solve(n, x, a):\n    # (g) = (a_1, ..., a_n) is a principal ideal since F_2[x] is a PID\n    g = functools.reduce(gcd, a)\n\n    # count h in F_2[x] s.t. h g <= x\n    cnt = 0\n    h = 0\n    for k in reversed(list(range(x.bit_length() - g.bit_length() + 1))):\n        bit = 1 << (g.bit_length() + k - 1)\n        if (x & bit):\n            cnt += 1 << k\n        if (x & bit) != (h & bit):\n            h ^= g << k\n    cnt += (h <= x)\n    return cnt % 998244353\n\n\ndef main():\n    n, x = input().split()\n    n = int(n)\n    x = int(x, 2)\n    a = [ int(input(), 2) for _ in range(n) ]\n    print((solve(n, x, a)))\n\ndef __starting_point():\n    main()\n\n\n__starting_point()"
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
