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
        _SRC = "#!/usr/bin/env python3\n# -*- coding: utf-8 -*-\n\nn = int(input())\n\nb_a = {}\nfor n_ in range(n):\n    b, a = input().split()\n\n    replaced = False\n    for k in b_a:\n        if b_a[k] == b:\n            b_a[k] = a\n            replaced = True\n    if not replaced:\n        b_a[b] = a\n\nprint(len(b_a))\nfor k in b_a:\n    print(k + \" \" + b_a[k])\n"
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
