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
        _SRC = "from sys import stdin, stdout\n\nn = int(stdin.readline().rstrip())\np = list(map(int,stdin.readline().rstrip().split()))\n\nif n==1:\n    print(p[0])\nelse:\n    removeDict={i:0 for i in range(1,n+1)}\n    l1 = p[0]\n    removeDict[l1]-=1\n    l2 = 0\n    for i in range(1,n):\n        if p[i]>l2:\n            if p[i]>l1:\n                l2=l1\n                l1=p[i]\n                removeDict[l1]-=1\n            else:\n                l2=p[i]\n                removeDict[l1]+=1\n    maxN = 1\n    maxRemove=-10\n    for i in range(1,n+1):\n        if removeDict[i]>maxRemove:\n            maxN = i\n            maxRemove = removeDict[i]\n    \n    print(maxN)\n"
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
