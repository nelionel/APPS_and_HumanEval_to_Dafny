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
        _SRC = "import os, sys, bisect, copy\nfrom collections import defaultdict, Counter, deque\nfrom functools import lru_cache   #use @lru_cache(None)\nif os.path.exists('in.txt'): sys.stdin=open('in.txt','r')\nif os.path.exists('out.txt'): sys.stdout=open('out.txt', 'w')\n#\ndef input(): return sys.stdin.readline()\ndef mapi(arg=0): return map(int if arg==0 else str,input().split())\n#------------------------------------------------------------------\n\nn,k,d = mapi()\nplc = list(mapi())\ngr = defaultdict(list)\nfor i in range(1,n):\n    u,v = mapi()\n    gr[u].append([v,i])\n    gr[v].append([u,i])\nq = deque()\nfor i in plc:\n    q.append((i,0))\nvis = {}\nres = [0]*(n+1)\nwhile q:\n    tmp,par = q.popleft()\n    if tmp in vis:\n        continue\n    vis[tmp] = 1\n    for item in gr[tmp]:\n        if item[0] != par:\n            if item[0] in vis:\n                res[item[1]] = 1\n            else:\n                q.append((item[0],tmp))\ncnt = 0\nans = []\nfor i in range(1,n+1):\n    if res[i]==1:\n        cnt+=1\n        ans.append(i)\nprint(cnt)\nprint(*ans)"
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
