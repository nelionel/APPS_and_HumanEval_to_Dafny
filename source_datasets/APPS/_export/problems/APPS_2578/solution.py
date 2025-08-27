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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn,m=list(map(int,input().split()))\nFR=[list(map(int,input().split())) for i in range(m)]\n\n#UnionFind\n\nGroup=[[i,1] for i in range(n+1)]\n\ndef find(x):\n    while Group[x][0] != x:\n        x=Group[x][0]\n    return x\n\ndef Union(x,y):\n    if find(x) != find(y):\n        SUM=Group[find(y)][1]+Group[find(x)][1]\n        Group[find(y)][0]=Group[find(x)][0]=min(find(y),find(x))\n        Group[find(y)][1]=SUM\n\n        \n\nfor j in range(m):\n    if len(FR[j])<=2:\n        continue\n    for k in range(2,len(FR[j])):\n        Union(FR[j][k],FR[j][k-1])\n\nANS=[]\nfor i in range(1,n+1):\n    ANS.append(Group[find(i)][1])\n\nprint(*ANS)\n"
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
