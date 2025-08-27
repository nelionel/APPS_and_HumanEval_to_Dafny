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
        _SRC = "\nt = int(input())\n\nfor loop in range(t):\n\n    n,x = list(map(int,input().split()))\n    a = list(map(int,input().split()))\n\n    ss = sum(a)\n\n    if ss % x != 0:\n        print (n)\n    else:\n\n        ans = -1\n        for i in range(n):\n\n            if a[i] % x != 0:\n                ans = n-i-1\n                break\n\n        for i in range(n-1,-1,-1):\n\n            if a[i] % x != 0:\n                ans = max(ans , i)\n                break\n\n        print (ans)\n"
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
