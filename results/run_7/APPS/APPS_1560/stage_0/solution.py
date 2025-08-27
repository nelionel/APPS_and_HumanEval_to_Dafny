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
        _SRC = "#!/usr/bin/env python3\n# -*- coding: utf-8 -*-\n\ndef f(first, s):\n    second = 'r' if first == 'b' else 'b'\n    alt = [first, second]\n\n    error = [0, 0]\n    for i,ch in enumerate(s):\n        shouldbe = alt[i % 2]\n        if ch != shouldbe:\n            error[i % 2] += 1\n\n    return max(error)\n\ndef main():\n    n = int(input())\n    s = input()\n    print(min(f('r', s), f('b', s)))\n\nmain()    \n"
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
