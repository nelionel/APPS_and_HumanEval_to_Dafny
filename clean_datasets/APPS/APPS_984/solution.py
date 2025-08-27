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
        _SRC = "from collections import deque\n\nnodes = []\nparents = []\nvalues = []\nbroken = []\nupperBound = []\nlowerBound = []\n\nn = int(input())\n\nfor _ in range(n):\n    v, l, r = map(int, input().split())\n    nodes.append((v, l - 1, r - 1))\n    parents.append(-1)\n    values.append(v)\n    broken.append(False)\n    upperBound.append(10 ** 9)\n    lowerBound.append(-10 ** 9)\n\nfor i, (v, l, r) in enumerate(nodes):\n    if l > -1:\n        parents[l] = i\n    if r > -1:\n        parents[r] = i\n\nroot = -1\nfor i in range(n):\n    if parents[i] == -1:\n        root = i\n\nproc = deque([root])\nwhile len(proc) > 0:\n    node = proc.popleft()\n    v, l, r = nodes[node]\n    if l > -1:\n        proc.append(l)\n        upperBound[l] = min(upperBound[node], v)\n        lowerBound[l] = lowerBound[node]\n        if not (lowerBound[l] <= nodes[l][0] <= upperBound[l]):\n            broken[l] = True\n    if r > -1:\n        proc.append(r)\n        upperBound[r] = upperBound[node]\n        lowerBound[r] = max(lowerBound[node], v)\n        if not (lowerBound[r] <= nodes[r][0] <= upperBound[r]):\n            broken[r] = True\n        \ns = set([])\nfor v, b in zip(values, broken):\n    if not b:\n        s.add(v)\n\nans = 0\nfor v in values:\n    if v not in s:\n        ans += 1\n\nprint(ans)"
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
