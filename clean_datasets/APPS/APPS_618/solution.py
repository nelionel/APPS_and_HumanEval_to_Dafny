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
        _SRC = "x = input()\nz = input()\na, b = -1, -1\np, q ='', ''\np = x[:x.find('|')]\nq = x[x.find('|') + 1:]\nn = 0\nwhile n < len(z):\n    if len(p) < len(q):\n        p += z[n]\n    else:\n        q += z[n]\n    n += 1\nif len(p) == len(q):\n    print(p, '|', q, sep = '')\nelse:\n    print('Impossible')\n"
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
