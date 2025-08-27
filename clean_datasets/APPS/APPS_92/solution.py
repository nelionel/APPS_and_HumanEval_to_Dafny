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
        _SRC = "a, b, c = map(int, input().split())\nd = 1073741824\np = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]\nt = [{} for i in range(101)]\nans = {}\nfor i in p:\n    j = i\n    m = 1\n    while j < 101:\n        for k in range(j, 101, j):\n            t[k][i] = m\n        j = j * i\n        m += 1\ns = 0\nfor i in range(1, a + 1):\n    for j in range(1, b + 1):\n        q = {}\n        for x in t[i].keys() | t[j].keys():\n            q[x] = t[i].get(x, 0) + t[j].get(x, 0)\n        ij = i * j\n        for k in range(1, c + 1):\n            ijk = ij * k\n            if ijk in ans: s += ans[ijk]\n            else:\n                y = 1\n                for x in q.keys() | t[k].keys():\n                    y = y * (q.get(x, 0) + t[k].get(x, 0) + 1)\n                ans[ijk] = y\n                s += y\n\nprint(s)"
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
