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
        _SRC = "#!usr/bin/env python3\nfrom collections import defaultdict, deque\nfrom heapq import heappush, heappop\nfrom itertools import permutations, accumulate\nimport sys\nimport math\nimport bisect\ndef LI(): return [int(x) for x in sys.stdin.readline().split()]\ndef I(): return int(sys.stdin.readline())\ndef LS():return [list(x) for x in sys.stdin.readline().split()]\ndef S():\n    res = list(sys.stdin.readline())\n    if res[-1] == \"\\n\":\n        return res[:-1]\n    return res\ndef IR(n):\n    return [I() for i in range(n)]\ndef LIR(n):\n    return [LI() for i in range(n)]\ndef SR(n):\n    return [S() for i in range(n)]\ndef LSR(n):\n    return [LS() for i in range(n)]\n\nsys.setrecursionlimit(1000000)\nmod = 1000000007\n\ndef solve():\n    n,k = LI()\n    a = LI()\n    a.sort()\n    d = defaultdict(lambda : 0)\n    c = defaultdict(lambda : 0)\n    s = [0]\n    for i in a:\n        d[i] += i\n        c[i] += 1\n        s.append(s[-1]+i)\n    ans = float(\"inf\")\n    p = -1\n    for i in a:\n        if i == p:\n            continue\n        if k <= c[i]:\n            ans = 0\n            break\n        l,r = bisect.bisect_left(a,i),bisect.bisect_right(a,i)\n        m = r\n        if m >= k:\n            ns = l*(i-1)-s[l]\n            su = ns+k-c[i]\n            if su < ans:\n                ans = su\n        m = n-l\n        if m >= k:\n            ns = s[n]-s[r]-(n-r)*(i+1)\n            su = ns+k-c[i]\n            if su < ans:\n                ans = su\n        ns = s[n]-s[r]-(n-r)*(i+1)+l*(i-1)-s[l]\n        su = ns+k-c[i]\n        if su < ans:\n            ans = su\n        p = i\n    print(ans)\n    return\n\n#Solve\ndef __starting_point():\n    solve()\n\n__starting_point()"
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
