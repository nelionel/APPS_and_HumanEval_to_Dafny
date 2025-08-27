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
        _SRC = "from sys import stdin\nfrom decimal import Decimal as D\ninput = stdin.readline\nn = int(input())\nadj = [[] for i in range(n+1)]\ntree = [[] for i in range(n+1)]\nvisit = [-1]*(n+1)\nlength = [-1]*(n+1)\nfor i in range(n-1):\n    a, b = map(int,input().split())\n    adj[a].append(b)\n    adj[b].append(a)\nbfsord = []\n\nfrom collections import deque\nQ = deque()\nQ.append(1)\nvisit[1] = 0\nwhile len(Q):\n    p = Q.popleft()\n    bfsord.append(p)\n    for q in adj[p]:\n        if visit[q] != -1: continue\n        visit[q] = visit[p]+1\n        Q.append(q)\n        tree[p].append(q)\n\nfor p in reversed(bfsord):\n    if not tree[p]: length[p] = D(0)\n    else: length[p] = D(1) + sum(length[q] for q in tree[p])/len(tree[p])\nprint(length[1])"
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
