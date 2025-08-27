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
        _SRC = "def __starting_point():\n\n    n = int( input() )\n\n    maxX = [-1]*100005\n    for _ in range(n):\n        px,py = [int(x) for x in input().split()]\n        maxX[py] = max( maxX[py] , px )\n\n    #print( maxX[:2] )\n\n    w = [int(x) for x in input().split()]\n\n    p = [-1]*100005\n    p[0] = 0\n    wdict = dict()\n    wdict[0] = (0,0)\n    res = []\n    for wi in w:\n        if wi in wdict:\n            px , py = wdict.pop(wi)\n            res.append( (px,py) )\n            if maxX[py] > px:\n                wdict[py-(px+1)] = (px+1,py)\n                p[py] += 1\n            if maxX[py+1] != -1 and p[py+1] == -1:\n                wdict[py+1] = (0,py+1)\n                p[py+1] += 1\n        else:\n            break\n\n    if len(res) == n:\n        print(\"YES\")\n        for ares in res:\n            print(ares[0],ares[1])\n    else:\n        print(\"NO\")\n__starting_point()"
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
