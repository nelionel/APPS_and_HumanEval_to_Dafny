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
        _SRC = "def division(n):\n    if n < 2:\n        return []\n    prime_fac = []\n    for i in range(2,int(n**0.5)+1):\n        cnt = 0\n        while n % i == 0:\n            n //= i\n            cnt += 1\n        if cnt!=0:prime_fac.append((i,cnt))\n    if n > 1:\n        prime_fac.append((n,1))\n    return prime_fac\n\nn = int(input())\ndiv = division(n)\nans = 0\nfor i,e in div:\n    b = 1\n    while b <= e:\n        e -= b\n        b += 1\n        ans += 1\nprint(ans)\n"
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
