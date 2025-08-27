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
        _SRC = "import sys\nn,m=map(int,input().split())\nred=[]\n\nfor i in range(n):\n    a,b=map(int,input().split())\n    red.append(a*b)\n\nd={}\nfor i in range(m):\n    a,b=map(int,input().split())\n    p=a*b\n    if p in d:\n        d[p]+=1\n    else:\n        d[p]=1\n\nan=0\nfor i in range(n):\n    if red[i] in d and d[red[i]]>0:\n        an+=1\n        d[red[i]]-=1\n    \nprint(an)"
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
