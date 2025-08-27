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
        _SRC = "def mi():\n    return map(int, input().split())\n \n'''\n5\n1 2 3 4 5\n'''\nfor _ in range(1):\n    n = int(input())\n    a = list(mi())\n    a.sort()\n    k = 0\n    out = [0]*n\n    for i in range(1,n,2):\n        out[i] = a[k]\n        k+=1\n    for i in range(0,n,2):\n        out[i] = a[k]\n        k+=1\n    ans = 0\n    a = out\n    for i in range(1,n-1):\n        if a[i]<a[i-1] and a[i]<a[i+1]:\n            ans+=1\n    print (ans)\n    print (*out)"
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
