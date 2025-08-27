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
        _SRC = "import sys\nn,m,s,f=list(map(int,sys.stdin.readline().split()))\nL=[]\nR=[]\nT=[]\nfor i in range(m):\n    t,l,r=list(map(int,sys.stdin.readline().split()))\n    T.append(t)\n    L.append(l)\n    R.append(r)\n\nif(f>s):\n    i=s\n    step=1\n    ind=0\n    Ans=\"\"\n    while(i!=f):\n        if(ind>=m or T[ind]!=step):\n            Ans+=\"R\"\n            i+=1\n        else:\n            if((i>=L[ind] and i<=R[ind]) or (i+1>=L[ind] and i+1<=R[ind])):\n                Ans+=\"X\"\n            else:\n                Ans+=\"R\"\n                i+=1\n            ind+=1\n        step+=1\nelse:\n    i=s\n    step=1\n    ind=0\n    Ans=\"\"\n    while(i!=f):\n        if(ind>=m or T[ind]!=step):\n            Ans+=\"L\"\n            i-=1\n        else:\n            if((i>=L[ind] and i<=R[ind]) or (i-1>=L[ind] and i-1<=R[ind])):\n                Ans+=\"X\"\n            else:\n                Ans+=\"L\"\n                i-=1\n            ind+=1\n        step+=1\nsys.stdout.write(Ans+\"\\n\")\n"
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
