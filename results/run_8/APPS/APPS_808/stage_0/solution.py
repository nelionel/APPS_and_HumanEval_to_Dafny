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
        _SRC = "s = input()\n\nif '.' not in s:\n    s = s + '.'\n\np, q = s.strip('0').split('.')\nif not p:\n    t = q.strip('0')\n    e = len(t) - len(q) - 1\n    l = t[0]\n    r = t[1:]\nelse:\n    e = len(p) - 1\n    l = p[0]\n    r = (p[1:] + q).rstrip('0')\n\nif l:\n    print(l, end='')\nelse:\n    print(0, end='')\n\nif r:\n    print('.' + r, end='')\n\nif e:\n    print('E%d' % e)\nelse:\n    print()\n"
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
