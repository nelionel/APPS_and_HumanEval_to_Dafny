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
        _SRC = "def solve(a):\n    seen = set()\n    for i in range(len(a)):\n        c = 0\n        for j in range(i+2,len(a)):\n            c += a[j-1]\n            if a[i]^a[j] == c:\n                seen.add((i,j))\n            if c >= 2*a[i]:\n                break\n    \n    for i in range(len(a)-1,-1,-1):\n        c = 0\n        for j in range(i-2,-1,-1):\n            c += a[j+1]\n            if a[i]^a[j] == c:\n                seen.add((j,i))\n            if c >= 2 *a[i]:\n                break\n    print(len(seen))\n            \n\n\nn = int(input())\na = list(map(int,input().split()))\nsolve(a)"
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
