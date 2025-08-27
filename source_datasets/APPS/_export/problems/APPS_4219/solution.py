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
        _SRC = "#ABC147\u3000C\u3000\u3084\u3063\u3066\u308b\u9014\u4e2d\nn=int(input())\nl=[]\nfor i in range(n):\n  a=int(input())\n  l_=[]\n  for j in range(a):\n    xy=list(map(int,input().split()))\n    l_.append(xy)\n  l.append(l_)\nans=0\nfor i in range(2**n):\n  table=[0]*n\n  flag=False\n  for j in range(n):\n    if (i>>j)&1:\n      table[j]=1\n  for j in range(n):\n    for k in l[j]:\n   \n      if k[1]!=table[k[0]-1] and table[j]==1:\n        flag=True\n        break\n\n        if flag:\n          break\n\n  if flag==True:\n    continue\n\n\n  ans = max(ans, table.count(1))\n\n\nprint(ans)"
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
