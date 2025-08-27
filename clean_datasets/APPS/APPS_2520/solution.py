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
        _SRC = "import collections\nN, M, K = map(int, input().split())\nfriend = [[] for i in range(N)]\nblock = [[] for i in range(N)]\ngraph = [-1] * N\nfor i in range(M):\n  a, b = map(int, input().split())\n  friend[a-1].append(b-1)\n  friend[b-1].append(a-1)\n  \nfor i in range(K):\n  c, d = map(int, input().split())\n  block[c-1].append(d-1)\n  block[d-1].append(c-1)\n  \n#print(friend, block)\n\nused = [True] * N\nfor i in range(N):\n  if used[i]:\n    q = [i]\n    used[i] = False\n    graph[i] = i\n    while q:\n      now = q.pop()\n      for j in friend[now]:\n        if used[j]:\n          graph[j] = graph[now]\n          q.append(j)\n          used[j] = False\n          \n          \n#print(graph)          \ngg = dict(collections.Counter(graph))  \n#print(gg)\n\nfor i in range(N):\n  nn = graph[i]\n  size = gg[nn]\n  ans = size - 1\n  for j in friend[i]:\n    if nn == graph[j]:\n      ans -= 1\n  for j in block[i]:\n    if nn == graph[j]:\n      ans -= 1\n  print(ans, end = \" \")\n\n\n"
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
