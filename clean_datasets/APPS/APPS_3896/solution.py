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
        _SRC = "M = 10 ** 9 + 7\ndef solve1(x):\n    n = len(x)\n    x = int(x, 2)\n    ans = 0\n    for a in range(2 ** n):\n        for c in range(2 ** n):\n            b = a ^ x\n            d = c ^ x\n            if a < c and b > d:\n                ans += 1\n    return ans % M\n\ndef solve2(x):\n    return int(x, 2) * pow(2, (len(x) - 1), M) % M\n\nx = input()\n# print(solve1(x))\nprint(solve2(x))\n\n\n"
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
