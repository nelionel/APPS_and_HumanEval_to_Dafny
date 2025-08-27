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
        _SRC = "from itertools import *\ndef f(x):\n    x -= 1\n    ret = 0\n    if x == 0:\n        ret = 1\n    else:\n        while x != 0:\n            ret += 1\n            x //= 7\n    return ret\n\ndef g(d):\n    ret = 0\n    for v in d:\n        ret = ret * 7 + v\n    return ret\n\n\n\nn, m = list(map(int, input().split()))\na = f(n)\nb = f(m)\nif a + b > 7:\n    print(0)\nelse:\n    ans = 0\n    for p in permutations(list(range(7)), a + b):\n        if g(p[:a]) < n and g(p[a:]) < m:\n            ans += 1\n    print(ans)\n\n\n"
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
