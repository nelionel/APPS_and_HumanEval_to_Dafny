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
        _SRC = "import sys\nfrom itertools import *\nfrom math import *\ndef solve():\n    n,m,leftbank,rightbank = map(int, input().split())\n    a = list(map(int, input().split()))\n    b = list(map(int, input().split()))\n    l = list(map(int, input().split()))\n    smallx = leftbank\n    leftbest, rightbest, distbest = -100, -100, 100000000\n    for i, bcord, length in zip(count(), b, l):\n        wanty = bcord * smallx / rightbank\n        ll , rr = 0, n - 1\n        while ll < rr:\n            mm = (ll + rr + 1) // 2\n            if a[mm] > wanty: rr = mm - 1\n            else: ll = mm\n        for pos in range(ll - 1, ll + 2):\n            if pos >= 0 and pos < n:\n                first = sqrt(smallx * smallx + a[pos] * a[pos])\n                second = sqrt((rightbank -leftbank)*(rightbank - leftbank) + (bcord - a[pos])*(bcord - a[pos]))\n                totaldist = first + second + length\n                if totaldist < distbest:\n                    distbest = totaldist\n                    leftbest = pos\n                    rightbest = i\n    print(leftbest + 1, rightbest + 1)\n\n\nif sys.hexversion == 50594544 : sys.stdin = open(\"test.txt\")\nsolve()"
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
