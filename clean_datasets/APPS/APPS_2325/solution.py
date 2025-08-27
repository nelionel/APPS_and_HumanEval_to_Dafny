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
        _SRC = "md = 10 ** 9 + 7\n\ndef cnk(n, k):\n    if k > n//2:\n        k = n - k\n    ans = 1\n    for i in range(n-k+1, n+1):\n        ans *= i\n    for i in range(2, k+1):\n        ans //= i\n    ans = ans % md\n    return ans\n\n\ndef factor(n):\n    pws = []\n    dv = 2\n    lp = 0\n    while n % dv == 0:\n        lp += 1\n        n //= dv\n    if lp:\n        pws.append(lp)\n    dv = 3\n    while n > 1 and dv * dv <= n:\n        lp = 0\n        while n % dv == 0:\n            lp += 1\n            n //= dv\n        if lp:\n            pws.append(lp)\n        dv += 2\n    if n > 1:\n        pws.append(1)\n    return pws\n\n\ndef main():\n    q = int(input())\n    for __ in range(q):\n        x, y = input().split()\n        x, y = int(x), int(y)\n        ans = pow(2, y - 1, md)\n        for f in factor(x):\n            cm = cnk(f + y - 1, y - 1)\n            ans = (ans * cm) % md\n        print(ans)\n\n\ndef __starting_point():\n    main()\n__starting_point()"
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
