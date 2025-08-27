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
        _SRC = "def sol(a,k):\n    n=len(a)\n    if(k==0):return 1\n    if(k==1):\n        v=set()\n        for x in a:\n            v.add(x)\n        return len(v)\n    if(n<k or n<1 or k<1):\n        return 0\n    if(n==k):\n        return 1\n    sz=max(3000,n)\n    v1=[0]*sz\n    v2=[0]*sz\n    v3=[0]*sz\n    v2[n-1]=1\n    v3[a[n-1]-1]=1\n    for i in range(n-2,-1,-1):\n        if(i<0):break\n        v2[i]=v2[i+1]\n        if(v3[a[i]-1]==0):\n            v2[i]+=1\n            v3[a[i]-1]=1\n    for j in range(1,k):\n        v3=[0]*sz\n        v1[n-1]=0\n        for i in range(n-2,-1,-1):\n            v1[i]=v1[i+1]\n            v1[i]=v1[i]+v2[i+1]\n            v1[i] = v1[i] - v3[a[i] - 1]\n            v3[a[i] - 1] = v2[i + 1]\n        v2=v1.copy()\n    return v1[0]\nn,k=list(map(int,input().split()))\ns=input()\nar=[]\nfor x in s:\n    ar.append(ord(x))\nans=0\ncur=n\nwhile cur>=0:\n    mx=min(k,sol(ar,cur))\n    k-=mx\n    ans+=(n-cur)*mx\n    cur-=1\nif(k!=0):\n    print(-1)\nelse:\n    print(ans)\n"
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
