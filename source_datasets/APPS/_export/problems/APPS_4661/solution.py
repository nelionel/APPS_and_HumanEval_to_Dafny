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
        _SRC = "# Enter your code here. Read input from STDIN. Print output to STDOUT\ndef sqr(a):\n    return a*a*a\nn=int(input())\nif(n==0):\n    print(\"[]\")\nelif(n==1):\n    print(\"[0]\")\nelse:\n    ar=[0]*n\n    ar[0]=0\n    ar[1]=1\n    for i in range(2,n):\n        ar[i]=ar[i-1]+ar[i-2]\n\n    ar=list(map(sqr,ar))\n    print(ar)\n"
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
