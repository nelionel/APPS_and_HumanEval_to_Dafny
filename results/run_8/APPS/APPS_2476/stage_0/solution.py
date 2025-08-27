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
        _SRC = "N = int(input())\nA = list(map(int,input().split()))\nfrom collections import Counter\nfrom bisect import bisect\nvs = list(Counter(A).values())\nvs.sort()\ncums = [0]\nfor v in vs:\n    cums.append(cums[-1] + v)\n\ndef is_ok(k,m):\n    j = bisect(vs,m)\n    z = cums[j] + m*(len(vs)-j)\n    return z >= m*k\n\nans = []\nfor k in range(1,N+1):\n    if k > len(vs):\n        ans.append(0)\n    else:\n        ok = 0\n        ng = N//k + 1\n        while ng-ok > 1:\n            m = (ok+ng)//2\n            if is_ok(k,m):\n                ok = m\n            else:\n                ng = m\n        ans.append(ok)\n\nprint(*ans, sep='\\n')"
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
