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
        _SRC = "from math import gcd\nfor _ in range(int(input())):\n    n = int(input())\n    l = list(map(int,input().split()))\n    newList = sorted(l)\n    m = newList[0]\n    div = newList[0]\n    for i in range(n):\n        if l[i]!=newList[i]:\n            div = gcd(div,l[i])\n    if div%m==0:\n        print(\"YES\")\n    else:\n        print(\"NO\")"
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
