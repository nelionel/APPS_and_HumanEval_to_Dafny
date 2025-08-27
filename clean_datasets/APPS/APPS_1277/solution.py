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
        _SRC = "ma = lambda :list(map(int,input().split()))\nn,u,v = ma()\nu,v = u-1,v-1\ntree = [[] for i in range(n)]\nimport collections\n\nfor i in range(n-1):\n    a,b = ma()\n    tree[a-1].append(b-1)\n    tree[b-1].append(a-1)\nque = collections.deque([(v,0)])\nvis = [False]*n\ndist_v = [0]*n\nwhile que:\n    now,c = que.popleft()\n    vis[now] = True\n    dist_v[now] = c\n    for node in tree[now]:\n        if not vis[node]:\n            que.append((node,c+1))\nque = collections.deque([(u,0)])\nvis = [False]*n\ndist_u = [0]*n\nwhile que:\n    now,c = que.popleft()\n    vis[now] = True\n    dist_u[now] = c\n    for node in tree[now]:\n        if not vis[node]:\n            que.append((node,c+1))\nans = 0\nfor i in range(n):\n    if dist_u[i] < dist_v[i]:\n        ans = max(ans,dist_v[i])\nprint((ans-1))\n"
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
