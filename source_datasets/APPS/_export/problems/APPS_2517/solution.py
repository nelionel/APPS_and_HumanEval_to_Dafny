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
        _SRC = "def main():\n    import itertools\n    n,m,r=list(map(int,input().split()))\n    rx=[int(i) for i in input().split()]\n    inf=100000000\n    wf=[[inf]*n for i in range(n)]\n    for i in range(n):\n        wf[i][i]=0\n\n    for i in range(m):\n        a,b,c=list(map(int,input().split()))\n        wf[a-1][b-1]=c\n        wf[b-1][a-1]=c\n\n    for k in range(n):\n        for i in range(n):\n            for j in range(n):\n                if wf[i][j]>wf[i][k]+wf[k][j]:\n                    wf[i][j]=wf[i][k]+wf[k][j]\n    cnt=0\n    l=list(itertools.permutations([i for i in range(r)]))\n    cnt=inf\n    for i in l:\n        cnt_sub=0\n        for j in range(r-1):\n            cnt_sub+=wf[rx[i[j]]-1][rx[i[j+1]]-1]\n        cnt=min(cnt,cnt_sub)\n    print(cnt)\nmain()\n"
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
