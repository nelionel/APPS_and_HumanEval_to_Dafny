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
        _SRC = "3\n\nimport sys\n\n# 1\u2009<=\u2009n,\u2009d\u2009<=\u20091000, 1\u2009<=\u2009k\u2009<=\u200910**9\nn, k, d = list(map(int, sys.stdin.readline().split()))\n\nno_sol = False\nsolution = [[1 for j in range(n)] for i in range(d)]\n\n\ndef schedule(i, j, level):\n    nonlocal no_sol\n    if level >= d:\n        no_sol = True\n        return\n    count = j - i\n    chunk = count // k\n    extra = count % k\n    r = i\n    for t in range(min(k, count)):\n        size = chunk + (1 if t < extra else 0)\n        for z in range(size):\n            solution[level][r+z] = t+1\n        if size > 1:\n            schedule(r, r + size, level + 1)\n        r += size\n\nif k == 1:\n    if n > 1:\n        no_sol = True\nelse:\n    schedule(0, n, 0)\n\nif no_sol:\n    print(-1)\nelse:\n    for l in solution:\n        print(' '.join(str(x) for x in l))\n"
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
