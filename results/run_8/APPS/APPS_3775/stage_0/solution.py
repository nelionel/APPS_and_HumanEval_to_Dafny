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
        _SRC = "\nimport sys\n#sys.stdin=open(\"data.txt\")\ninput=sys.stdin.readline\n\nn,m=list(map(int,input().split()))\n\npossible1=[set() for _ in range(200)]\npossible2=[set() for _ in range(200)]\nweird=[0]*15\n\np1=list(map(int,input().split()))\np2=list(map(int,input().split()))\n\nfor i in range(n):\n    for j in range(m):\n        a=sorted(p1[i*2:i*2+2])\n        b=sorted(p2[j*2:j*2+2])\n        if a==b: continue\n        got=-1\n        if a[0] in b: got=a[0]\n        if a[1] in b: got=a[1]\n        if got==-1: continue\n        weird[got]=1\n        possible1[a[0]*11+a[1]].add(got)\n        possible2[b[0]*11+b[1]].add(got)\n\nif sum(weird)==1:\n    print(weird.index(1))\nelif max(len(i) for i in possible1)==1 and max(len(i) for i in possible2)==1:\n    print(0)\nelse:\n    print(-1)\n"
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
