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
        _SRC = "N,M,K = map(int,input().split())\n\nINF = 10**6+1\nfrom collections import defaultdict\n\nincoming = defaultdict(list)\noutgoing = defaultdict(list)\n\nfor _ in range(M):\n  d,f,t,c = map(int,input().split())\n  if t == 0:\n    incoming[d].append((c,f-1))\n  if f == 0:\n    outgoing[d].append((c,t-1))\n\nincoming_dates = sorted(incoming.keys())\noutgoing_dates = sorted(outgoing.keys(),reverse=True)\n\n\n\nLi = []\nmark = [False]*N\ncnt = 0\ncosts = [0]*N\ntotal_cost = 0\n\nfor d in incoming_dates:\n  for c,x in incoming[d]:\n    if mark[x]:\n      if costs[x] > c:\n        total_cost += c-costs[x]\n        costs[x] = c\n    else:\n      mark[x] = True\n      cnt += 1\n      costs[x] = c\n      total_cost += c\n\n  if cnt == N:\n    Li.append((d,total_cost))\n\n\nLo = []\nmark = [False]*N\ncnt = 0\ncosts = [0]*N\ntotal_cost = 0\n\nfor d in outgoing_dates:\n  for c,x in outgoing[d]:\n    if mark[x]:\n      if costs[x] > c:\n        total_cost += c-costs[x]\n        costs[x] = c\n    else:\n      mark[x] = True\n      cnt += 1\n      costs[x] = c\n      total_cost += c\n\n  if cnt == N:\n    Lo.append((d,total_cost))\n\nLo.reverse()\n\n\nif not Li or not Lo:\n  print(-1)\n  return\n\n\n# print(Li,Lo)\n\nfrom bisect import bisect\n\nbest = float('inf')\n\nfor d,c in Li:\n  i = bisect(Lo,(d+K+1,0))\n  if i >= len(Lo):\n    break\n  else:\n    best = min(best,c+Lo[i][1])\n\nif best == float('inf'):\n  print(-1)\nelse:\n  print(best)"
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
