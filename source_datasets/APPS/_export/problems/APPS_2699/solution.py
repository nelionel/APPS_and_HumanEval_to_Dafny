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
        _SRC = "# cook your dish here\na=int(input())\np=list(map(int,input().split()))\nfor n in p:\n    # n=int(input())\n    a=[1]\n    b=[2]\n    c=[4]\n    d=[3]\n    j=1\n    k=1\n    for i in range(n-1):\n        a.append(a[i]+3*(j))\n        b.append(b[i]+3*(j))\n        c.append(c[i]+6*(j))\n        d.append(d[i]+3*(j))\n        j*=2\n        # k+\n    print(*a)\n    print(*b)\n    print(*c)\n    print(*d)"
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
