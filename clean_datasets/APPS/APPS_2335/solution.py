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
        _SRC = "n=int(input())\nnfirst,rc,bc,memr,memb,memg,dr,db,s,rl,bl,gl,lg=13*[0]\nfor i in range(n):\n    a=input().split(\" \")\n    if a[1]==\"G\":\n        if memg==0:\n            gl=int(a[0])\n        if nfirst:\n            if memr>0:\n                dr=max(dr,int(a[0])-memr)\n            if memb>0:\n                db=max(db,int(a[0])-memb)\n            s+=min(2*(int(a[0])-memg),3*(int(a[0])-memg)-dr-db)\n        dr,db,rc,bc=4*[0]\n        memr,memb,memg=3*[int(a[0])]\n        nfirst=True\n        lg+=1\n    elif a[1]==\"R\":\n        rc+=1\n        if memr==0:\n            rl=int(a[0])\n        if memr>0 and nfirst:\n            dr=max(dr,int(a[0])-memr)\n        memr=int(a[0])\n    elif a[1]==\"B\":\n        bc+=1\n        if memb==0:\n            bl=int(a[0])\n        if memb>0 and nfirst:\n            db=max(db,int(a[0])-memb)\n        memb=int(a[0])\nif lg>0:\n    if rc>0:\n        s+=memr-memg\n    if bc>0:\n        s+=memb-memg\n    if rl>0:\n        s+=gl-rl\n    if bl>0:\n        s+=gl-bl\nelse:\n    s+=memr-rl+memb-bl\nprint(s)"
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
