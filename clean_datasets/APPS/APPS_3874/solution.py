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
        _SRC = "m,n=list(map(int,input().split()))\ns=[input().strip() for i in range(m)]\na=list([int(x)-1 for x in input().split()])\nstmpl=s[a[0]]\nf=1\ndef peres(s1,s2):\n\treturn ''.join([i if i==j else '?' for i,j in zip(s1,s2)])\nfor i in a:\n\tif len(stmpl)!=len(s[i]):\n\t\tf=0\n\t\tbreak\n\tstmpl=peres(stmpl,s[i])\nfor i,e in enumerate(s):\n\tif i in a:\n\t\tcontinue\n\tif len(stmpl)==len(e) and stmpl==peres(stmpl,e):\n\t\tf=0\n\t\tbreak\nif f:\n\tprint('Yes')\n\tprint(stmpl)\nelse:\n\tprint('No')\n"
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
