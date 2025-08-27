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
        _SRC = "t1  = map(int,input().strip())\nt2 = map(int,input().strip())\nar1 = [0] * 10\nar2  = [0]*10\nfor j in t1:\n    ar1[j]+=1\nfor j in t2:\n    ar2[j]+=1\nar1[2]+=ar1[5]\nar1[6]+=ar1[9]\nar1[5]=ar1[9]=0\nar2[2]+=ar2[5]\nar2[6]+=ar2[9]\nar2[5]=ar2[9]=0\nprint(int(min(map(lambda x:ar2[x]/ar1[x] if ar1[x]!=0 else 100500 ,range(10)))))"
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
