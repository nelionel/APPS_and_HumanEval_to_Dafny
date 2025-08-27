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
        _SRC = "p, m = [i for i, x in enumerate(input(), 1) if x == '1'], int(input())\nr, q = [(-1, 0, 0, [])], 'NO'\nwhile r:\n    x, d, s, t = r.pop()\n    if s == m: \n        q = 'YES\\n' + ' '.join(map(str, t))\n        break\n    for y in p:\n        if y != x and y > d: r.append((y, y - d, s + 1, t + [y]))\nprint(q)\n"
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
