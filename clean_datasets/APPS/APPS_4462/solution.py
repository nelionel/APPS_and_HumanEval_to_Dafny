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
        _SRC = "#!/usr/bin/env python\n\nn = int(input())\na = list(map(int, input().split()))\n\nn2 = 0 \nn4 = 0 \nfor i in range(n):\n    if a[i]%4 == 0:\n        n4 += 1\n    elif a[i]%2 == 0:\n        n2 += 1\n\nok = True\nif n2 == 0:\n    if n4 >= n//2:\n        ok = True\n    else:\n        ok = False\nelse:\n    n1 = n-n2-n4\n    n1 += 1\n    nn = n1+n4\n    if n4 >= nn//2:\n        ok = True\n    else:\n        ok = False\n\nif ok: \n    print('Yes')\nelse:\n    print('No')"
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
