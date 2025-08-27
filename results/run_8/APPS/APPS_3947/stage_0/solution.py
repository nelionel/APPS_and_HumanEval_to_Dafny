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
        _SRC = "n = input()\n\ns = []\n\na = 0\n\nfor i in map(int, input().split()):\n\n    while len(s) > 1 and min(s[-2], i)>=s[-1]:\n\n        a += min(i, s[-2])\n\n        del(s[-1])\n\n    s.append(i)\n\ns.sort()\n\nprint(a + sum(s[0: -2]))\n\n\n\n# Made By Mostafa_Khaled\n"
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
