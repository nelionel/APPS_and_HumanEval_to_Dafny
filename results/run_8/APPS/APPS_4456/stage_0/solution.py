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
        _SRC = "n,k=map(int,input().split())\naa=list(map(int,input().split()))\nbb=list(map(int,input().split()))\nab=\"abcdefghijklmnopqrstuvwxyz\"\n#print(len(ab))\nss={}\nj=0\nit=[]\nfor i in aa:\n    ss[i]=j\n    j+=1\njj=0\nfor i in bb:\n    ind=ss[i]\n    j,ind=sorted([jj,ind])\n    it.append([j,ind])\n  #  print(i,jj,ind)\n    jj+=1\n    \nit.sort()\ndo=1\nma=it[0][1]\nres=[]\nst=it[0][0]\n\nfor i in it[1:]:\n    if i[0]<=ma:\n        ma=max(ma,i[1])\n        \n    else:\n        do+=1\n        res.append([st,ma])\n        st=i[0]\n        ma=i[1]\n\n    j+=1\nif res==[]:\n    res=[[0,n-1]]\nelse:\n    if res[-1][1]!=n-1:\n        res.append([res[-1][1]+1,n-1])\nif len(res)<k:\n    print(\"NO\")\nelse:\n    print(\"YES\")\n    if len(res)>k:\n      #  print(res[:k-1])\n       # print(res)\n        res=res[:k-1]+[[res[k-1][0],n-1]]\n    kk=-1\n    res.sort()\n    ll=[0]*n\n    for i in res:\n        kk+=1\n        for j in range(i[0],i[1]+1):\n            ll[aa[j]-1]=ab[kk]\n    for i in ll:\n        print(i,end=\"\")\n    print()\n    \n\n    \n"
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
