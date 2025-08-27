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
        _SRC = "n,m = map(int,input().split())\ngraph = [[float(\"inf\")]*(n+1) for _ in range(n+1)]\nfor i in range(m):\n  a,b,c = map(int,input().split())\n  graph[a][b] = c\n  graph[b][a] = c\n\n    \n\ndef dijkstra(s,cost):\n  d = [float(\"inf\")]*(n+1)\n  used = [False]*(n+1)\n  d[s] = 0\n  \n  while True:\n    v = -1\n    for i in range(1,n+1):\n      if (not used[i]) and (v == -1):\n        v = i\n      elif (not used[i]) and d[i] < d[v]:\n        v = i\n    if v == -1:\n      break\n    used[v] = True\n               \n    for j in range(1,n+1):\n      d[j] = min(d[j],d[v]+cost[v][j])\n  return d\n\nans = 0\nfor i in range(1,n):\n  d = dijkstra(i,graph)\n  for j in range(i+1,n+1):\n    if i == j:\n      continue\n    if graph[i][j] != float(\"inf\") and graph[i][j] > d[j]:\n      ans += 1\nprint(ans)"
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
