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
        _SRC = "import math\nn,m=map(int,input().split())\nneigh=[]\nfor i in range(n):\n    neigh.append([])\nfor i in range(m):\n    a,b=map(int,input().split())\n    neigh[a-1].append(b-1)\n    neigh[b-1].append(a-1)\nseen=set()\nindex=[0]*n\ndiams=[]\ntrees=0\nfor i in range(n):\n    if i not in seen:\n        trees+=1\n        index[i]=trees\n        seen.add(i)\n        layer=[i]\n        prev=None\n        pars=[None]\n        while layer!=[]:\n            newlayer=[]\n            newpars=[]\n            for i in range(len(layer)):\n                vert=layer[i]\n                par=pars[i]\n                for child in neigh[vert]:\n                    if child!=par:\n                        newlayer.append(child)\n                        newpars.append(vert)\n                        index[child]=trees\n                        seen.add(child)\n            prev=layer\n            layer=newlayer\n            pars=newpars\n        far=prev[0]\n        layer=[[far]]\n        pars=[None]\n        prev=None\n        while layer!=[]:\n            newlayer=[]\n            newpars=[]\n            for i in range(len(layer)):\n                vert=layer[i][-1]\n                par=pars[i]\n                for child in neigh[vert]:\n                    if child!=par:\n                        newlayer.append(layer[i]+[child])\n                        newpars.append(vert)\n            prev=layer\n            layer=newlayer\n            pars=newpars\n        diam=prev[0]\n        lent=len(diam)\n        mid=diam[lent//2]\n        diams.append((lent-1,mid))\ndiams.sort(reverse=True)\nposs=[diams[0][0]]\nif len(diams)>1:\n    poss.append(math.ceil(diams[0][0]/2)+1+math.ceil(diams[1][0]/2))\nif len(diams)>2:\n    poss.append(math.ceil(diams[1][0]/2)+2+math.ceil(diams[2][0]/2))\nprint(max(poss))\ncent=diams[0][1]\nfor i in range(len(diams)-1):\n    print(cent+1,diams[i+1][1]+1)"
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
