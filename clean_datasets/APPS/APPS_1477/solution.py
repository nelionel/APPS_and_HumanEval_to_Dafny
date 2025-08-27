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
        _SRC = "n, m  = (int(x) for x in input().strip().split())\n\ncoproc = [int(x) for x in input().strip().split()]\nedges = []\nfor _ in range(m):\n  edges.append((int(x) for x in input().strip().split()))\n\ninorder = [0] * n \nadj = [[] for _ in range(n)]\nfor u, v in edges:\n  adj[v].append(u)\n  inorder[u] += 1\n  \nqueue0 = [u for u in range(n) if inorder[u]==0 and not coproc[u]]\nqueue1 = [u for u in range(n) if inorder[u]==0 and coproc[u]]\n\nres = 0 \n\nwhile len(queue0)>0 or len(queue1)>0:\n  \n  while queue0:\n    next0 = []\n    for u in queue0:\n      for v in adj[u]:\n        inorder[v] -= 1 \n        if inorder[v] == 0:\n          if coproc[v]:\n            queue1.append(v)\n          else:\n            next0.append(v)\n    queue0 = next0\n    \n  if queue1:\n    res += 1   # coproc call\n  \n  \n  while queue1:\n    next1 = []\n    for u in queue1:\n      for v in adj[u]:\n        inorder[v] -= 1 \n        if inorder[v] == 0:\n          if coproc[v]:\n            next1.append(v)\n          else:\n            queue0.append(v)\n    queue1 = next1\n  \nprint(res)"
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
