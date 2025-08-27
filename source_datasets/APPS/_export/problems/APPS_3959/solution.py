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
        _SRC = "import sys\nfrom collections import defaultdict, Counter\n\nP = 10 ** 9 + 7\n\ndef factmod(n):\n    res = 1\n    for i in range(2, n+1):\n        res *= i\n        res %= P\n\n    return res\n\ndef solve():\n    n, m = list(map(int, input().split()))\n    colour = {i:0 for i in range(1, m+1)}\n    colour_map = {}\n    for i, line in enumerate(sys.stdin):\n        A = [int(x) for x in line.split()]\n        count = Counter(A)\n\n        if count[A[0]] == 1:\n            count.pop(A[0])\n        else:\n            count[A[0]] -= 1\n\n        for c in count:\n            p = (colour[c], i, count[c])\n            if p in colour_map:\n                colour[c] = colour_map[p]\n            else:\n                colour[c] = colour_map[p] = len(colour_map) + 1\n\n    count = Counter(list(colour.values()))\n\n    res = 1\n    for c in count:\n        res *= factmod(count[c])\n        res %= P\n\n    return res\n\nprint(solve())\n"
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
