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
        _SRC = "import random\n\nn = int(input())\n\nbest = n\n\nl = list(map(int, input().split()))\ncandidates = set()\ncandidates.add(2)\n\ndef gcd(x, y):\n    while(y): \n       x, y = y, x % y \n    return x\n\ndef factAdd(n):\n    for c in candidates:\n        while n % c == 0:\n            n //= c\n            \n    test = 3\n    while test * test <= n:\n        while n % test == 0:\n            candidates.add(test)\n            n //= test\n        test += 2\n    if n > 1:\n        candidates.add(n)\n\nfor i in range(100):\n    a = random.randint(0, n - 1)\n    b = random.randint(0, n - 1)\n\n    diff = [-1, 0, 1]\n    \n    for d1 in diff:\n        a1 = l[a] + d1\n        if a1:\n            for d2 in diff:\n                a2 = l[b] + d2\n                if a2:\n                    factAdd(gcd(a1, a2))\n\nfor cand in candidates:\n    count = 0\n    for v in l:\n        if v <= cand:\n            count += (cand - v)\n        else:\n            v2 = v % cand\n            count += min(v2, cand - v2)\n    if count < best:\n        best = count\nprint(best)\n"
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
