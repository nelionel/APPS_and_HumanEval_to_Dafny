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
        _SRC = "from collections import defaultdict\ndef main():\n    n, k = map(int, input().split(\" \"))\n    a = list(map(int, input().split(\" \")))\n    s = []\n    ord = [-1]*(n+1)\n    u = 1\n    while ord[u] == -1:\n        ord[u] = len(s)\n        s.append(u)\n        u = a[u-1]\n    l = len(s) - ord[u]\n    if k < ord[u]:\n        print(s[k])\n    else:\n        print(s[(k-ord[u])%l+ord[u]])\n\n'''\ndef main():\n    n, k = map(int, input().split(\" \"))\n    a = list(map(lambda i: int(i)-1, input().split(\" \")))\n    s = [0]\n    d = defaultdict(lambda:0)\n    x = a[0]\n    for i in range(n):\n        s.append(x)\n        x = a[x]\n\n    bb=None\n    for i in range(n):\n        d[s[i]] += 1\n        if d[s[i]] ==2:\n            bb=s[i]\n            break\n\n    cc = s.index(bb)\n    s[cc]=-1\n    dd = s.index(bb)\n    loop_len = dd-cc\n    s[cc]=s[dd]\n        \n    if bb ==None or k < cc:\n        print(s[k]+1)\n    else:\n        y = (k-cc) % loop_len\n        print(s[y+cc]+1)\n'''\ndef __starting_point():\n    main()\n__starting_point()"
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
