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
        _SRC = "for _ in range(int(input())):\n    n=int(input())\n    l=list(map(int,input().split()))\n    a=[]\n    lis=[]\n    prevsign=-1\n    if l[0]>0:\n        prevsign=1\n    else:\n        prevsign=0\n    i=0\n    for i in l:\n        if (i>0 and prevsign==1) or (i<0 and prevsign==0):\n            lis.append(i)\n        else:\n            if prevsign==1:\n                a.append(max(lis))\n                lis=[]\n                lis.append(i)\n                prevsign=0\n            else:\n                a.append(max(lis))\n                lis=[]\n                lis.append(i)\n                prevsign=1\n    \n    if prevsign==1:\n        a.append(max(lis))\n        lis=[]\n        lis.append(i)\n        prevsign=0\n    else:\n        a.append(max(lis))\n        lis=[]\n        lis.append(i)\n        prevsign=1\n    print(sum(a))\n        \n"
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
