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
        _SRC = "h1, a1, c1 = list(map(int, input().split()))\nh2, a2 = list(map(int, input().split()))\nd = []\nwhile h2 > 0:\n\tif h2 <= a1:\n\t\th2 -= a1\n\t\td.append('STRIKE')\n\telse:\n\t\tif h1 <= a2:\n\t\t\td.append('HEAL')\n\t\t\th1 += c1\n\t\telse:\n\t\t\td.append('STRIKE')\n\t\t\th2 -= a1\n\th1 -= a2\nprint(len(d))\nfor i in d:\n\tprint(i)\n"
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
