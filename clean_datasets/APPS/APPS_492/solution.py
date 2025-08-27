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
        _SRC = "a, b = input().split(' ')\nn = int(input())\n\nd = {'v': 0, '>': 1, '^': 2, '<': 3}\n\na, b = d[a], d[b]\n\nccw = bool((a + n) % 4 == b)\ncw = bool((a - n) % 4 == b)\n\nif cw and not ccw:\n\tprint('cw')\nelif ccw and not cw:\n\tprint('ccw')\nelse:\n\tprint('undefined')\n"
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
