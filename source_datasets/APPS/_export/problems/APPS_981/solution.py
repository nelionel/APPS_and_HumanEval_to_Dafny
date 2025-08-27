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
        _SRC = "import sys\nv=int(sys.stdin.readline())\n\nA=list(map(int,sys.stdin.readline().split()))\n\nind=1\nvol=A[0]\n\nfor i in range(1,10):\n    if(A[i-1]<vol):\n        vol=A[i-1]\n        ind=i\n    elif(A[i-1]==vol and i>ind):\n        vol=A[i-1]\n        ind=i\n\nused=(v//vol)*vol\n\nrest=v-used\n\nx=rest-1\nz=0\nans=list(str(ind)*(v//vol))\n\nwhile(len(ans)!=0 and x!=rest and z<len(ans)):\n    x=rest\n    for i in range(9,0,-1):\n        if(A[i-1]-A[ind-1]<=rest):\n            rest-=A[i-1]-A[ind-1]\n            ans[z]=str(i)\n            z+=1\n            break\nAns=\"\"\nfor item in ans:\n    Ans+=item\nif(len(Ans)==0):\n    print(-1)\nelse:\n    sys.stdout.write(Ans)\n\n"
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
