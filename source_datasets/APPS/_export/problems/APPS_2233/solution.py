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
        _SRC = "k = int(input())\nfor i in range(k):\n    n = int(input())\n    s1 = input()\n    s2 = input()\n    q = None\n    for i in range(n):\n        if s1[i] != s2[i]:\n            if q is None:\n                q = s1[i], s2[i]\n            elif q == (s1[i], s2[i]):\n                q = 1\n            else:\n                print('No')\n                break\n    else:\n        if q == 1:\n            print('Yes')#isinstance(q, tuple):\n        else:\n            print('No')"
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
