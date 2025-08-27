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
        _SRC = "R=lambda:list(map(int,input().split()))\nn,a,b=R()\nxy = [R() for _ in range(n)]\nans = 0\ndef f(xy1, xy2):\n    tans = 0\n    for _ in range(2):\n        for __ in range(2):\n            if (xy1[0]+xy2[0]<=a and max(xy1[1], xy2[1])<=b) or\\\n                (max(xy1[0], xy2[0])<=a and xy1[1]+xy2[1]<=b):\n                tans=max(tans, xy1[0]*xy1[1] + xy2[0]*xy2[1])\n            xy2[0], xy2[1] = xy2[1], xy2[0]\n        xy1[0], xy1[1] = xy1[1], xy1[0]\n    return tans\nfor i in range(n):\n    for j in range(i+1,n):\n        ans=max(ans, f(xy[i], xy[j]))\nprint(ans)\n"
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
