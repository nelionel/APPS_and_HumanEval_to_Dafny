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
        _SRC = "n, m = [int(x) for x in input().split()]\nn_rem = [n//5]*5\nm_rem = [m//5]*5\nfor i in range(n%5):\n    n_rem[(i+1)%5] += 1\nfor i in range(m%5):\n    m_rem[(i+1)%5] += 1\nprint((n_rem[0]*m_rem[0] + n_rem[1]*m_rem[4] +\n      n_rem[2]*m_rem[3] + n_rem[3]*m_rem[2] + n_rem[4]*m_rem[1]))\n\n"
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
