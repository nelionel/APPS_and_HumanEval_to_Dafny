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
        _SRC = "# written with help of editorial\nn, m = list(map(int, input().split()))\na = list(map(int, input().split()))\n\ndef gcd(x, y):\n    while y:\n        x, y = y, x % y\n    return x\n\ng = 0\nfor x in a:\n    g = gcd(g, x - 1)\n\nanswer = 0\n\ndef process(x):\n    nonlocal answer\n    if x % 2 == 0:\n        return 0\n    for i in range(30):\n        v = 2 ** i * x\n        if v > m:\n            break\n        answer += m - v\n\nfor i in range(1, g + 1):\n    if i * i > g:\n        break\n    if g % i:\n        continue\n    process(i)\n    if i * i != g:\n        process(g // i)\n\nprint(answer)\n"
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
