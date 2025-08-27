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
        _SRC = "a, b, x, y = map(int, input().split())\nif a >= x:\n    if b >= y:\n        print('Vasiliy')\n    else:\n        z = y - b\n        t = max(x - z, 0)\n        if a - z <= t:\n            print('Polycarp')\n        else:\n            print('Vasiliy')\nelse:\n    if b <= y:\n        print('Polycarp')\n    else:\n        z = x - a\n        t = max(y - z, 0)\n        if b - z <= t:\n            print('Polycarp')\n        else:\n            print('Vasiliy')"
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
