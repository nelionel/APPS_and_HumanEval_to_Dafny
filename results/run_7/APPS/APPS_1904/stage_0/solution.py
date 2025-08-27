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
        _SRC = "input()\nres_h = 0\nres_ha = 0\nres_har = 0\nres_hard = 0\nfor s, a in zip(input(), list(map(int, input().split()))):\n\tif s == 'h':\n\t\tres_h += a\n\telif s == 'a':\n\t\tres_ha = min(res_ha + a, res_h)\n\telif s == 'r':\n\t\tres_har = min(res_har + a, res_ha)\n\telif s == 'd':\n\t\tres_hard = min(res_hard + a, res_har)\nprint(res_hard)\n"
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
