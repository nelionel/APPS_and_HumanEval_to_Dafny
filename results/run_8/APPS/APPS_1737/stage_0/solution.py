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
        _SRC = "from collections import defaultdict\n\nn=int(input())\nd=defaultdict(dict)\nfor i in range(n):\n    x=input()\n    x=x.split()\n    if i==0:\n        P = x\n    q=int(input())\n    Con=[]\n    for j in range(q):\n        Con.append(input().split())\n    if i!=n-1:\n        input()\n    d[x[0]][x[1]]=Con\nver=[P]\nans={}\nwhile ver:\n    next_ans = {}\n    for v in ver:\n        C=d[v[0]][v[1]]\n        for n_v in C:\n            if n_v[0] not in ans and n_v[0]!=P[0]:\n                if n_v[0] in next_ans:\n                    if int(n_v[1])>int(next_ans[n_v[0]]):\n                        next_ans[n_v[0]]=n_v[1]\n                else:\n                    next_ans[n_v[0]]=n_v[1]\n    ans.update(next_ans)\n    ver=list(next_ans.items())\nl=list(ans.items())\nprint(len(l))\nl.sort()\nfor k,v in l:\n    print(k,v)\n"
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
