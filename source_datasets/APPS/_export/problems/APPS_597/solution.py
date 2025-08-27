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
        _SRC = "from collections import deque\nn,m = [int(x) for x in input().split()]\nadj = [[] for x in range(n+1)]\nfor _ in range(1,n):\n\ta,b = [int(x) for x in input().split()]\n\tadj[a].append(b)\n\tadj[b].append(a)\nchaos = [int(x) for x in input().split()]\ns = chaos[0]\nchaos = set(chaos)\ncc = [0]*(n+1)\nst = deque()\nst.append((s,-1))\nwhile len(st):\n\tu,e = st.pop()\n\tif u<0:\n\t\tif e>=0:\n\t\t\tcc[e] += cc[-u]\n\t\tcontinue\n\tif u in chaos:\n\t\tcc[u] +=1\n\tst.append((-u,e))\n\t\n\tfor v in adj[u]:\n\t\tif v!=e:\n\t\t\tst.append((v,u))\n\t\n#dfs(s,-1)\nadj = [list([v for v in u if cc[v]>0]) for u in adj]\na = (s,0)\nst = deque()\nst.append((a[0],-1,0))\nwhile len(st):\n\tu,e,h = st.pop()\n\tif h>a[1]:\n\t\ta = (u,h)\n\telif h==a[1] and u<a[0]:\n\t\ta = (u,h)\n\tfor v in adj[u]:\n\t\tif v!=e:\n\t\t\tst.append((v,u,h+1))\nb = a\na = (a[0],0)\nst = deque()\nst.append((a[0],-1,0))\nwhile len(st):\n\tu,e,h = st.pop()\n\tif h>a[1]:\n\t\ta = (u,h)\n\telif h==a[1] and u<a[0]:\n\t\ta = (u,h)\n\tfor v in adj[u]:\n\t\tif v!=e:\n\t\t\tst.append((v,u,h+1))\nprint(min(a[0],b[0]))\nprint(2*(n-cc.count(0))-a[1])\n"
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
