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
        _SRC = "import time\n\nn, m =map(int, input().split())\n\nnames={None:0}\n\ncount={i:0 for i in range(1, m+1)}\n\na=[0]*(n+1)\n\nfor i in range(n):\n    l=list(input().split())\n    if l[0]=='2':\n        if l[1] not in names:\n            names[l[1]]=len(names)\n        a[i]=names[l[1]]\n        count[a[i]]=count[a[i]]+1\n    # else a[i] stays 0\n\ndense=[set() for _ in range(m+1)]\n\nbulk=set()\n\n# filling dense array of arrays\nfor i in range(n):\n    if a[i]==0:\n        bulk.clear()\n        continue\n    if a[i] in bulk: continue\n    for j in bulk:\n        dense[j].add(a[i])\n        dense[a[i]].add(j)\n    bulk.add(a[i])\n\nres=0\nhappy=set()\nunhappy=set()\nmindep=99\n\nindependent=set()\ndependent=set()\nfor i in range(1, m+1):\n    if len(dense[i])==0: independent.add(i)\n    else:\n        dependent.add(i)\n        if len(dense[i])<mindep:\n            mindep=len(dense[i])\n\n# print([i for i in dependent if mindep==len(dense[i])])\n\nfor k in list(dependent):\n    # iterate to... too sly\n    happy.clear()\n    unhappy.clear()\n    bulk.clear()\n    bulk.update(dependent)\n    happy.add(k)\n    bulk.remove(k)\n    for j in dense[k]:\n        if j in bulk:\n            unhappy.add(j)\n            bulk.remove(j)\n\n    # now making least connected happy\n    while bulk:\n        mini = min([len(dense[i]) for i in bulk])\n        for i in list(bulk):\n            if len(dense[i])==mini and (i in bulk):\n                happy.add(i)\n                bulk.remove(i)\n                for j in dense[i]:\n                    if j in bulk:\n                        unhappy.add(j)\n                        bulk.remove(j)\n                continue\n\n    res=max(res,len(happy))\n\nprint(res+len(independent))"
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
