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
        _SRC = "im = int(input())\n\nbest_steps = 0\nbest_length = 0\n\ndef rec(m, steps, substracted):\n    nonlocal best_steps, best_length \n    if m == 0:\n        if steps > best_steps:\n            best_steps = steps\n            best_length = substracted\n        elif steps == best_steps:\n            best_length = max(best_length, substracted)\n        return\n\n    a = 1\n    while (a + 1)**3 <= m:\n        a += 1\n\n    rec(m - a**3, steps + 1, substracted + a**3)\n\n    if a - 1 != 0:\n        rec(a**3-1-(a-1)**3, steps + 1, substracted + (a-1)**3)\n\nrec(im, 0, 0)\nprint(best_steps, best_length)"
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
