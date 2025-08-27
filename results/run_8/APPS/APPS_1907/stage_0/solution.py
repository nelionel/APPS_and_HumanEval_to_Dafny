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
        _SRC = "import sys\n\ndef inside(a,b):\n    return ((a[0]-b[0])**2 + (a[1]-b[1])**2) < (a[2]+b[2])**2\n\n\ndef main():\n    pi = 3.14159265358979323\n    n = int(sys.stdin.readline())\n    a = []\n    p = [-1]*n\n    for i in range(n):\n        x,y,r = map(int,sys.stdin.readline().split())\n        a.append([x,y,r])\n\n    for i in range(n):\n        for j in range(n):\n            if i==j :\n                continue\n            if inside(a[i],a[j]):\n                if a[i][2] < a[j][2]:\n                    if p[i] == -1:\n                        p[i] = j\n                    elif a[p[i]][2]>a[j][2]:\n                        p[i] = j\n                else:\n                    if p[j] == -1:\n                        p[j] = i\n                    elif a[p[j]][2]>a[i][2]:\n                        p[j] = i\n\n    q = []\n    for i in range(n):\n        if p[i] == -1:\n            q.append((i,True))\n\n    s = len(q)\n    ans = 0.0\n    for i in range(s):\n        c, b = q[i]\n        for j in range(n):\n            if p[j] == c:\n                q.append((j,True))\n        ans+= pi * a[c][2] * a[c][2]\n\n    q = q[s:]\n    while len(q)!=0 :\n        c,b = q.pop()\n        for j in range(n):\n            if p[j] == c:\n                q.append((j,not b))\n        if b:\n            ans+= pi * a[c][2] * a[c][2]\n        else:\n            ans-= pi * a[c][2] * a[c][2]\n\n    print(ans)\n\n\nmain()"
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
