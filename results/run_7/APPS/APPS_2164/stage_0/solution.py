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
        _SRC = "def ispalin(s):\n    ans = True\n    for i in range(len(s)):\n        if s[i] != s[len(s)-1-i]:\n            ans = False\n            break\n        if i > len(s)//2:\n            break\n    return ans\n\nfor _ in range(int(input())):\n    s = input()\n    k = ''\n    l = ''\n    for j in range(len(s)):\n        if s[j] == s[len(s)-1-j]:\n            k += s[j]\n            l = s[j] + l\n        else:\n            break\n    if j != len(s)-1:\n        t = ''\n        y = ''\n        for r in range(j,len(s)-j):\n            t += s[r]\n            if ispalin(t):\n                y = t\n        q = ''\n        v = ''\n        for r in range(len(s)-j-1,j-1,-1):\n            q = s[r] + q\n            if ispalin(q):\n                v = q\n        if len(v) > len(y):\n            print(k+v+l)\n        else:\n            print(k+y+l)\n    else:\n        print(s)\n"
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
