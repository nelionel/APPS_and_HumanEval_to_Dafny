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
        _SRC = "n, m = map(int, input().split())\nsum = n ** 2\ncolx = n\ncoly = n\nusedx = [False] * n\nusedy = [False] * n\nfor i in range(m):\n    x, y = map(int, input().split())\n    x -= 1\n    y -= 1\n    if not usedx[x]:\n        sum -= coly\n        usedx[x] = True\n        colx -= 1\n    if not usedy[y]:\n        sum -= colx\n        usedy[y] = True\n        coly -= 1\n    print(sum, end = ' ')\n"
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
