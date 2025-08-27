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
        _SRC = "n = int(input())\nT = input().split(' ')\nfor i in range(n):\n    T[i] = int(T[i])\nm = n+1\nif n == 1:\n    print(0)\nelse:\n    for a in range(-1, 2):\n        for b in range(-1, 2):\n            c = True\n            p = (T[1]+b) - (T[0]+a)\n            tot = 0\n            if a!=0:\n                tot+=1\n            if b!=0:\n                tot+=1\n            el = T[1]+b\n            for j in range(2, n):\n                if abs((T[j] - el) - p) <= 1:\n                    el += p\n                    if T[j] != el:\n                        tot+=1\n                else:\n                    c = False\n            if c:\n                m = min(m, tot)\n    if m <= n:\n        print(m)\n    else:\n        print(-1)\n"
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
