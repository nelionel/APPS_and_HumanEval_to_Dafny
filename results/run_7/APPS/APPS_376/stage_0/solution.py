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
        _SRC = "def sol():\n\n    n = int(input())\n    st = list(map(int, input().split(' ')))\n    d = {}\n    for x in range(n):\n        d[x] = []\n\n    st = [(st[i], i) for i in range(len(st))]\n    st = sorted(st)\n\n    for a0 in range(n - 1):\n        u, v = map(int, input().split(' '))\n        u, v = u - 1, v - 1\n        d[u].append(v)\n        d[v].append(u)\n\n    hardest = []\n    almost = []\n\n    single_hardest = st[-1][0]\n\n    for x in st[::-1]:\n        if x[0] == single_hardest:\n            hardest.append(x[1])\n        elif x[0] == single_hardest-1:\n            almost.append(x[1])\n        else:\n            break\n\n    def inter(a, b):\n        c = []\n        for x in a:\n            if x in b:\n                c.append(x)\n        return c\n\n    lower_bound = single_hardest\n\n    inte = d[hardest[0]]+[hardest[0]]\n    for h in hardest[1:]:\n        inte = inter(inte, d[h]+[h])\n\n    if not inte:\n        return (single_hardest+2)\n\n    if len(hardest) > 1:\n        return single_hardest+1\n\n    # hardest is len 1\n    if not almost:\n        return single_hardest\n\n    cand = st[-1][1]\n\n    for h in almost:\n        if h not in d[cand]:\n            return single_hardest+1\n    return single_hardest\n\nprint(sol())"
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
