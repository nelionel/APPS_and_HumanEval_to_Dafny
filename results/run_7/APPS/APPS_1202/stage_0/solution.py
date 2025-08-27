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
        _SRC = "n = int(input())\na = list(tuple(map(int,input().split())) for i in range(n))\n#a.append(tuple(map(int,input().split())))\nm = n // 2\nc = list('1' for i in range(m))\nd = list('1' for i in range(m))\n#for i in range(n):print(a[i][0],a[i][1])\nfor i in range(m,n):\n        if a[i][0] < a[n-i-1][1]:\n            c.append('1')\n        else:\n            c.append('0')\n        if a[n-i-1][0] > a[i][1]:\n            d.append('1')\n        else:\n            d.append('0')\nprint(''.join(c))\nprint(''.join(d))"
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
