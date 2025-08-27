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
        _SRC = "import traceback\nimport sys\nsys.setrecursionlimit(200010)\n\ntry:\n    # alpha = \"abcdefghijklmnopqrstuvwxyz\"\n\n    n = int(input())\n    a = [0]\n    a.extend(list(map(int, input().split())))\n    D = [[] for i in range(n+1)]\n    for i in range(n-1):\n        e1,e2 = (map(int, input().split()))\n        D[e1].append(e2)\n        D[e2].append(e1)\n\n    # for i in range(1,n+1):\n    #     if i not in D:\n    #         D[i] = []\n\n    visited = [False for i in range(n+1)]\n    cost = [a[i] for i in range(n+1)]\n    parent = [0 for i in range(n+1)]\n    val = 0\n\n    def dfs(s, depth):  \n        nonlocal visited\n        nonlocal cost  \n        nonlocal val  \n        nonlocal a\n        nonlocal D\n        stack = [(s,depth)]\n        while stack:\n            s, depth = stack[-1]\n            if visited[s]:\n                stack.pop()\n                cost[parent[s]]+=cost[s]\n                continue\n            else:    \n                visited[s] = True\n                val += depth*a[s]\n            for i in D[s]:\n                if not visited[i]:   \n                    parent[i] = s\n                    stack.append((i, depth+1))\n                    # cost[s]+=cost[i]\n\n    dfs(1, 0)\n\n    # ans = 1\n    max_cost = val\n    # print(max_cost)\n    visited = [False for i in range(n+1)]\n    cost[0] = sum(a)\n    def trav(s, some_val):\n        nonlocal cost  \n        nonlocal visited\n        nonlocal max_cost\n        nonlocal D \n        stack = [(s,some_val)]\n        while stack:\n            s, some_val = stack.pop()\n            visited[s] = True\n            # print(some_val, s)\n            if some_val>max_cost:\n                max_cost = some_val\n\n            for i in D[s]:\n                if not visited[i]:     \n                    # print(i, some_val, cost[s], cost[i])\n                    stack.append((i, some_val+(cost[0]-cost[i])-cost[i] ))\n\n\n    trav(1, val)\n    print(max_cost)\nexcept Exception as ex:\n    traceback.print_tb(ex.__traceback__)\n    print(ex)"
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
