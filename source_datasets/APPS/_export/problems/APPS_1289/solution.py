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
        _SRC = "n=int(input())\nc=[0]*n\na=[int(x) for x in input().split()]\nm=int(input())\nb=[int(x)-1 for x in input().split()]\nfor e in b:\n    c[e]+=1\nc[0]*=2\nc[-1]*=2\nd=0\ndf=0\nr=max([e//2 for e in c])\nc=[e-r*2 for e in c]\nif not any(c):\n    de=a[1]-a[0]\n    for i in range(1,n-1):\n        if a[i+1]-a[i]!=de:\n            print(-1)\n            break\n    else:\n        print(r*de*2*(n-1)-de)\nelse:\n    for i in range(n-1):\n        de=a[i+1]-a[i]\n        d+=min(c[i],c[i+1])*de\n        df+=de    \n    print(d+r*2*df)"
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
