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
        _SRC = "n, k = list(map(int, input().split()))\nm = n + 1\nif 2 * k > n - 1: print('-1')\nelse:\n    t = []\n    for i in range(1, k + 1):\n        t += [str(j) + ' ' + str(j + i) for j in range(1, m - i)]\n        t += [str(j) + ' ' + str(j + i - n) for j in range(m - i, m)]\n    print(k * n)\n    print('\\n'.join(t))\n"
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
