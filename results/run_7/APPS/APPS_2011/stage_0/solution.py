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
        _SRC = "import sys\nimport math\ninput = sys.stdin.readline\n\nn,m=map(int,input().split())\narr=[0]*n\nfor i in range(m):\n\tu,v,d=map(int,input().split())\n\tarr[u-1]-=d\n\tarr[v-1]+=d\n\npos=[]\nneg=[]\nfor i in range(n):\n\tif arr[i]>0:\n\t\tpos.append([i,arr[i]])\n\telif arr[i]<0:\n\t\tneg.append([i,-arr[i]])\n\n# print(pos,neg)\nans=[]\nj=0\nfor i in range(len(neg)):\n\twhile neg[i][1]>0:\n\t\t# print(j)\n\t\tif pos[j][1]>=neg[i][1]:\n\t\t\tans.append([neg[i][0]+1,pos[j][0]+1,neg[i][1]])\n\t\t\tpos[j][1]-=neg[i][1]\n\t\t\tneg[i][1]=0\n\t\t\tif pos[j][1]==0:\n\t\t\t\tj+=1\n\t\telse:\n\t\t\tans.append([neg[i][0]+1,pos[j][0]+1,pos[j][1]])\n\t\t\tneg[i][1]-=pos[j][1]\n\t\t\tpos[j][1]=0\n\t\t\tj+=1\n\nprint(len(ans))\nfor i in range(len(ans)):\n\tprint(*ans[i])"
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
