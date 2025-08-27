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
        _SRC = "import sys\ninput = sys.stdin.readline\n#lev contains height from root,lower neighbour, higher neighbours\n#lev[0] contains 0 (because it is the root), higher neighbours (=neighbours)\nn,m,q=map(int,input().split())\nmod=1000000007\nmxw=0\nwgts=[0]*n\nneig=[0]*n\nfor i in range(n):\n    neig[i]=[0]\n\nfor i in range(m):\n    a,b,w=map(int,input().split())\n    a-=1\n    b-=1\n    neig[a][0]+=1\n    neig[b][0]+=1\n    neig[a].append([b,w])\n    neig[b].append([a,w])\n    mxw=max(mxw,w)\n    wgts[a]=max(wgts[a],w)\n    wgts[b]=max(wgts[b],w)\nposs=[-1]*n\nposs[0]=0\nsol=0\ncurw=0\nhasmxw=[False]*n\nfor i in range(n):\n    if wgts[i]==mxw:\n        hasmxw[i]=True\nov=False\nl=0\nwhile l<q and not ov and l<3000:\n    newposs=[-1]*n\n    for i in range(n):\n        if poss[i]>=0:\n            for j in range(1,neig[i][0]+1):\n                newposs[neig[i][j][0]]=max(newposs[neig[i][j][0]],poss[i]+neig[i][j][1])\n    curmx=0\n    for i in range(n):\n        poss[i]=newposs[i]\n        if poss[i]>curmx:\n            curmx=poss[i]\n            ov=hasmxw[i]\n        else:\n            if poss[i]==curmx and hasmxw[i]:\n                ov=True\n    curw=curmx\n    sol+=curw\n    sol%=mod\n    l+=1\nif l==q:\n    print(sol)\nelse:\n    if ov:\n        rem=q-l\n        sol+=rem*curw\n        sol%=mod\n        sol+=mxw*((rem*(rem+1))//2)\n        sol%=mod\n        print(sol)\n    else:\n        rem=q-l\n        while not ov:\n            mx=0\n            for i in range(n):\n                if poss[i]==curw:\n                    mx=max(mx,wgts[i])\n            gd=-1\n            for i in range(n):\n                if wgts[i]>mx and poss[i]>=0:\n                    diff=wgts[i]-mx\n                    loss=curw-poss[i]\n                    loss+=diff-1\n                    att=loss//diff\n                    if gd==-1:\n                        gd=att\n                    gd=min(att,gd)\n            if gd==-1 or gd>rem:\n                sol+=rem*curw\n                sol+=mx*((rem*(rem+1))//2)\n                sol%=mod\n                ov=True\n            else:\n                sol+=(gd-1)*curw\n                sol+=mx*((gd*(gd-1))//2)\n                sol%=mod\n                for i in range(n):\n                    poss[i]+=gd*wgts[i]\n                    curw=max(curw,poss[i])\n                sol+=curw\n                rem-=gd\n        print(sol)"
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
