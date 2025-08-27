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
        _SRC = "t = int(input())\n\nfor _ in range(t):\n    s = [int(i) for i in input()]\n    ct0 = 0\n    ct1 = 0\n    \n    for i in s:\n        if i == 1:\n            ct1 += 1\n        else:\n            ct0 += 1\n            \n    ct = min(ct0, ct1)\n    if ct%2:\n        print(\"DA\")\n    else:\n        print(\"NET\")"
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
