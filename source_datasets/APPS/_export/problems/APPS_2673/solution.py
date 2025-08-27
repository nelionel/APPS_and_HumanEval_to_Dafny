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
        _SRC = "# cook your dish here\nfrom sys import stdin, stdout\nimport math\n# from itertools import permutations, combinations\nfrom collections import defaultdict,deque\n# import bisect\n# import heapq as hq\n\ndef bfs(d,n,d1,s):\n high=[-1 for x in range(n+1)]\n q=deque([0])\n high[0]=0\n while q:\n  node=q.popleft()\n  for x in d1[int(s[node])]:\n   if high[x]==-1:\n    high[x]=high[node]+1\n    q.append(x)\n  for x in d[node]:\n   if high[x]==-1:\n    high[x]=high[node]+1\n    q.append(x)\n print(high[n])\ndef main():\n try:\n  s=stdin.readline().strip()\n  n=len(s)\n  d=defaultdict(list)\n  \n  for i in range(1,len(s)):\n   d[int(s[i])].append(i)\n\n  high=[0]*(n+1)\n  visit=[False] *(n+1)\n  q=deque([0])\n  while q:\n   node=q.popleft()\n   if node==n-1:\n    break\n   for x in d[int(s[node])]:\n    if visit[x]==False:\n     visit[x]=True\n     q.append(x)\n     high[x]=high[node]+1\n   d[int(s[node])].clear()\n   if node-1>=0 and not visit[node-1]:\n    visit[node-1]=True\n    q.append(node-1)\n    high[node-1]=high[node]+1\n   if node+1<n and not visit[node+1]:\n    visit[node+1]=True\n    q.append(node+1)\n    high[node+1]=high[node]+1\n  print(high[n-1])\n except:\n  pass\n \ndef add(a, b, c):\n res = a + b;\n if (res >= c):return res - c;\n else:return res;\ndef mod(a, b, c):\n res = a * b\n if (res >= c):return res % c\n else:return res\ndef gcd(a, b):\n while b:\n  a, b = b, a % b\n return a\ndef lcm(a, b):\n w = a // gcd(a, b)\n return w * b\ndef expo(a, b):\n x, y = 1, a\n while (b > 0):\n  if (b & 1):\n   x = x * y\n  y = y * y\n  b >>= 1\n return x\ndef power(a, b, m):\n x, y = 1,\n while (b > 0):\n  if (b & 1):x = mod(x, y, m)\n  y = mod(y, y, m)\n  b >>= 1\n return x\ndef L():\n return list(map(int, stdin.readline().split()))\ndef In():\n return list(map(int, stdin.readline().split()))\ndef I():\n return int(stdin.readline())\nP = 1000000007\n\ndef __starting_point():\n main()\n\n\n\n__starting_point()"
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
