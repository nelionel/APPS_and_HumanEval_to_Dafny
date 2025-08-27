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
        _SRC = "import sys\n\nanswer = 1\nz = True\nprimes = []\nfor i in range (2, 5 * 10 ** 2):\n    v = True\n    for p in primes:\n        if i % p == 0:\n            v = False\n    if v == True:\n        primes.append(i)\n\nn = int(sys.stdin.readline().strip())\na = list(map(int, sys.stdin.readline().strip().split()))\nif sum(a) == n:\n    z = False\nfor i in range (0, n):\n    x = a[i]\n    a[i] = []\n    for p in primes:\n        if x % p == 0:\n            a[i].append([p, 1])\n            x = x // p\n            while x % p == 0:\n                x = x // p\n    if x != 1:\n        a[i].append([x, 1])\n\nneighbours = [[] for i in range (0, n)]\nfor i in range (0, n - 1):\n    line = sys.stdin.readline().strip().split()\n    neighbours[int(line[0]) - 1].append(int(line[1]) - 1)\n    neighbours[int(line[1]) - 1].append(int(line[0]) - 1)\n\nleaves = []\nfor i in range (0, n):\n    if len(neighbours[i]) == 1:\n        leaves.append(i)\n\n\nwhile len(leaves) > 1:\n    x = leaves.pop()\n    y = neighbours[x][0]\n    neighbours[y].remove(x)\n    if len(neighbours[y]) == 1:\n        leaves.append(y)\n    for p in a[x]:\n        for q in a[y]:\n            if p[0] == q[0]:\n                answer = max([answer, p[1] + q[1]])\n                q[1] = max([q[1],p[1]+1])\n\n\nif z == False:\n    print(0)\nelse:\n    print(answer)\n"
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
