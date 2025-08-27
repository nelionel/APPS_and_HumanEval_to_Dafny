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
        _SRC = "import  sys\nimport  math\ninput=sys.stdin.readline\n#sys.setrecursionlimit(1000000)\nmod=int(1000000007)\ni=lambda :map(int,input().split())\nn=int(input())\na=[int(x) for x in input().split()]\nt=[[0]*21 for i in range(300005)]\nfor i in range(n):\n    t[i][0]=a[i]\n\ndef build(n):\n    for j in range(1,20):\n        for i in range(n):\n            if i+(1<<j)-1>n-1:\n                break;\n            t[i][j]=max(t[i][j-1],t[i+(1<<(j-1))][j-1])\n\ndef query(p,q):\n    p,q=int(p),int(q)\n    log=int(math.log2(q-p+1))\n    m=t[p][log]\n    n=t[q-(1<<log)+1][log]\n    return max(m,n)\n\nb=[-1]*(n+2)\nbuild(n)\nmax1=-1\nans=0\nfor i in range(n):\n    max1=max(max1,b[a[i]])\n    b[a[i]]=i\n    x=b[1]\n    while x>max1:\n        if x<=max1:\n            break\n        p=query(x,i)\n        if p==i-x+1:\n            ans+=1\n            x=b[p+1]\n        else:\n            x=i-p+1\nprint(ans)"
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
