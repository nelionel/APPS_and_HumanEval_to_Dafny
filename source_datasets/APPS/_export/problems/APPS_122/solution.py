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
        _SRC = "def solve(n,a):\n    tot=0\n    for i in range(n):\n        tot+=a[i]\n    diffs = [] #alla suffix - prefix diffs[i]=prefix-suffix om delas innan element i\n    diffs.append(-tot)\n    for i in range(n):\n        tot-=2*a[i]\n        diffs.append(-tot)\n        if tot==0:\n            return (\"YES\")\n    for i in range(n):\n        diffmake=2*a[i]\n        j=binary(diffs,diffmake)\n        if j>i and j!=-1:\n            return (\"YES\")\n        j=binary(diffs,-diffmake)\n        if i>=j and j!=-1:\n            return (\"YES\")\n    return (\"NO\")\n\n\ndef binary(a,value):\n    hi=len(a)\n    lo=-1\n    while (lo+1<hi):\n        mi=(lo+hi)//2\n        if a[mi]==value:\n            return mi\n        if a[mi]<value:\n            lo=mi\n        else:\n            hi=mi\n    return -1\n\n\nn=int(input())\na = input().split()\nfor i in range (n):\n    a[i]=int(a[i])\nprint(solve(n,a))\n"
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
