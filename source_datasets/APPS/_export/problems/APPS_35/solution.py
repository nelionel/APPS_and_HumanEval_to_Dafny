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
        _SRC = "n,m=list(map(int,input().split()))\nf=[input() for _ in range(n)]\ndef clr(ss):\n    cc = None\n    for s in ss:\n        for c in s:\n            if cc is None:\n                cc = c\n            elif cc != c:\n                return None\n    return cc\nif n%3 == 0:\n    s = set()\n    for i in range(0,n,n//3):\n        ret = clr(f[i:i+n//3])\n        if ret is None:\n            continue\n        s.add(ret)\n    if len(s) == 3:\n        print('YES')\n        return\nif m%3 == 0:\n    s = set()\n    for j in range(0,m,m//3):\n        ff = []\n        for i in f:\n            ff.append(i[j:j+m//3])\n        ret = clr(ff)\n        if ret is None:\n            continue\n        s.add(ret)\n    if len(s) == 3:\n        print('YES')\n        return\nprint('NO')\n"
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
