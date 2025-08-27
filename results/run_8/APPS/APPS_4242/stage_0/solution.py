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
        _SRC = "A, B, K = map(int, input().split())\n\ndef make_divisors(n):\n    divisors = []\n    for i in range(1, int(n**.5)+1):\n        if n % i == 0:\n            divisors.append(i)\n            if i != n //i:\n                divisors.append(n//i)\n    divisors.sort()\n    return divisors\n\ndiv_A = make_divisors(A)\ndiv_B = make_divisors(B)\n\nl = []\nfor i in div_A:\n    for j in div_B:\n        if i == j:\n            l.append(i)\nprint(l[-K])"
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
