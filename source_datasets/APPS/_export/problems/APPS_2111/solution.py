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
        _SRC = "import sys\nfrom bisect import bisect\n\ndef input():\n\treturn sys.stdin.readline().strip()\n\ndef solve():\n\tn, q = list(map(int, input().split()))\n\twas = set()\n\tQ = [None]*q\n\tall = [0]*(2*q)\n\tfor i in range(q):\n\t\tx, y, t = input().split()\n\t\tx, y = int(x), int(y)\n\t\tQ[i] = (x, y, t)\n\t\tall[2*i] = x\n\t\tall[2*i+1] = y\n\tall.sort()\n\tV = [0]*(4*q)\n\tH = [0]*(4*q)\n\tfor x, y, t in Q:\n\t\tif (x,y) in was:\n\t\t\tprint(0)\n\t\telse:\n\t\t\twas.add((x,y))\n\t\t\tif t == 'L':\n\t\t\t\tTA = H\n\t\t\t\tTB = V\n\t\t\telse:\n\t\t\t\tx, y = y, x\n\t\t\t\tTA = V\n\t\t\t\tTB = H\n\t\t\tv = bisect(all, y) - 1 + q + q\n\t\t\tr = 0\n\t\t\twhile v > 0:\n\t\t\t\tr = max(r, TA[v])\n\t\t\t\tv //= 2\n\t\t\tc = x - r\n\t\t\tprint(c)\n\t\t\tr = bisect(all, x) - 1 + q + q\n\t\t\tl = bisect(all, x - c) + q + q\n\t\t\twhile l <= r:\n\t\t\t\tif l % 2 == 1:\n\t\t\t\t\tTB[l] = max(TB[l], y)\n\t\t\t\tif r % 2 == 0:\n\t\t\t\t\tTB[r] = max(TB[r], y)\n\t\t\t\tl = (l+1)//2\n\t\t\t\tr = (r-1)//2\n\nsolve()\n"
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
