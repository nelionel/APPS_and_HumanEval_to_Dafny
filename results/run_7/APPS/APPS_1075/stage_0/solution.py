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
        _SRC = "n=int(input())\nif n&1:\n\tprint(-1)\nelse:\n\tD,R=[False]*(10**6),[0]*(10**6)\n\ti,j=0,0\n\twhile True:\n\t\tD[j]=True\n\t\tR[i]=j\n\t\ti+=1\n\t\tif not D[(j+n)>>1]:\n\t\t\tj=(j+n)>>1\n\t\telif not D[j>>1]:\n\t\t\tj=j>>1\n\t\telse:\n\t\t\tbreak\n\tprint(\" \".join(str(R[i]) for i in range(n,-1,-1)))\n"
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
