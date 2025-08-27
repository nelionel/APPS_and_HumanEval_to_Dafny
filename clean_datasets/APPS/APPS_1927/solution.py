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
        _SRC = "#!usr/bin/env python3\nimport sys\nimport bisect\ndef LI(): return [int(x) for x in sys.stdin.readline().split()]\nmod = 1000000007\n\ndef solve():\n    def add(i,x):\n        while i < len(bit):\n            bit[i] += x\n            i += i&-i\n    def sum(i):\n        res = 0\n        while i > 0:\n            res += bit[i]\n            i -= i&-i\n        return res\n    n,m = LI()\n    a = LI()\n    bit = [0]*(n+m+2)\n    MIN = [i+1 for i in range(n)]\n    MAX = [i+1 for i in range(n)]\n    f = [i+m+1 for i in range(n)]\n    for i in range(n):\n        add(f[i],1)\n    M = m\n    for i in range(m):\n        ai = a[i]-1\n        MIN[ai] = 1\n        index = sum(f[ai])\n        if MAX[ai] < index:\n            MAX[ai] = index\n        add(M,1)\n        add(f[ai],-1)\n        f[ai] = M\n        M -= 1\n    for i in range(n):\n        index = sum(f[i])\n        if MAX[i] < index:\n            MAX[i] = index\n    for i in range(n):\n        print(MIN[i],MAX[i])\n    return\n\n#Solve\ndef __starting_point():\n    solve()\n\n__starting_point()"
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
