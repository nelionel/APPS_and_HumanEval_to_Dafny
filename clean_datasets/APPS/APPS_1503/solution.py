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
        _SRC = "# -*- coding: utf-8 -*-\n\"\"\"\ncreated by shhuan at 2018/10/20 22:37\n\n\"\"\"\n\n\"\"\"\n# Definition for a Node.\n\"\"\"\n\n\n\nN, M = list(map(int, input().split()))\n\nA = []\nloc = [{} for _ in range(M)]\nfor i in range(M):\n    a = [int(x) for x in input().split()]\n    A.append(a)\n    for iv, v in enumerate(a):\n        loc[i][v] = iv\n\nans = 0\nls = [0] * M\ni = 0\nwhile i < N:\n    v = A[0][i]\n    ls = [loc[j][v] for j in range(M)]\n    segl = 1\n\n    while all([l+segl < N for l in ls]) and all(A[il][l+segl] == A[0][ls[0]+segl] for il, l in enumerate(ls)):\n        segl += 1\n    ans += segl * (segl + 1) // 2\n    i += segl\n\n\nprint(ans)\n"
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
