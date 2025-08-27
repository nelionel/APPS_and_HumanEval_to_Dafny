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
        _SRC = "n = int(input())\nans = [1, 3, 5, 7, 9, 11, 13, 15]\ndct = \\\n{\n    1 : 1,\n    3 : 18,\n    5 : 1800,\n    7 : 670320,\n    9 : 734832000,\n    11 : 890786230,\n    13 : 695720788,\n    15 : 150347555\n}\nif n in ans:\n    print(dct[n])\nelse:\n    print(0)"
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
