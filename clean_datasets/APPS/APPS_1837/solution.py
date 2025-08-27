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
        _SRC = "n = int(input())\nA = list(map(int, input().split()))\n\ncnt = 0\nfor i in range(n):\n\tcnt += (A[i] == i)\n\nif cnt == n:\n\tprint(n)\nelse:\n\tind = False\n\tfor i in range(n):\n\t\tind |= (A[i] != i and A[A[i]] == i)\n\tif ind:\n\t    print(cnt + 2)\n\telse:\n\t\tprint(cnt + 1)"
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
