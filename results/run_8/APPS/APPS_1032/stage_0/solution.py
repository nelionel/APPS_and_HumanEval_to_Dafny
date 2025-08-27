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
        _SRC = "import sys\ninput = sys.stdin.readline\nn,p=map(int,input().split())\na=list(map(int,input().split()))\na.sort()\nmn=0\nmx=2000000000000000\nfor i in range(n):\n    d=a[i]-i\n    mn=max(d,mn)\n    if i>=p-1:\n        d2=a[i]-i+p-1\n        mx=min(mx,d2)\nprint(max(mx-mn,0))\nfor i in range(mn,mx):\n    print(i,end=\" \")"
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
