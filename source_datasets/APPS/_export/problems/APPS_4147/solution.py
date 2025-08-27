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
        _SRC = "N,A,B,C = map(int,input().split())\nl = [int(input()) for _ in range(N)]\nans = float(\"inf\")\nfor i in range(4**N):\n    a,b,c = [],[],[]\n    cost = 0\n    for j in range(N):\n        r = (i//(4**j)) % 4\n        if r == 1:\n            a.append(l[j])\n        elif r == 2:\n            b.append(l[j])\n        elif r == 3:\n            c.append(l[j])\n    if a and b and c:\n        cost += sum(max((len(x)-1), 0)*10 for x in [a,b,c])\n        a = sum(a)\n        b = sum(b)\n        c = sum(c)\n        cost += sum(abs(x-y) for x,y in [(a,A),(b,B),(c,C)])\n        ans = min(ans, cost)\nprint(ans)"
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
