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
        _SRC = "n=int(input())\na=list(map(int,input().split()))\nif n==1:\n    print(-1)\n    return\na.sort()\nd=[]\nfor i in range(1,n):\n    d.append(a[i]-a[i-1])\nif min(d)==max(d)==0:\n    print(1)\n    print(a[0])\nelif n==2:\n    if d[0]%2:\n        print(2)\n        print(a[0]-d[0],a[1]+d[0])\n    else:\n        print(3)\n        print(a[0]-d[0],a[0]+d[0]//2,a[1]+d[0])\nelif min(d)==max(d):\n    print(2)\n    print(a[0]-d[0],a[-1]+d[0])\nelse:\n    m1=0\n    m2=0\n    for i in range(1,n-1):\n        if d[i]<d[m1]: m1=i\n        if d[i]>d[m2]: m2=i\n    c=d.count(d[m1])\n    if c==n-2 and d[m1]*2==d[m2]:\n        print(1)\n        print(a[m2]+d[m1])\n    else:\n        print(0)"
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
