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
        _SRC = "n, m, k = [int(x) for x in input().split()]\nE = [[] for _ in range(n)]\nfor i in range(m):\n    a, b = [int(x) for x in input().split()]\n    E[a - 1].append((b - 1, i))\n    E[b - 1].append((a - 1, i))\n\n\nQ = [0]\nINFTY = n + 1\nlevels = [INFTY] * n\nlevels[0] = 0\nE_min = [[] for _ in range(n)]\n# bfs\nwhile len(Q) > 0:\n    city = Q.pop(0)\n    for adj, i in E[city]:\n        if levels[city] + 1 <= levels[adj]:\n            if levels[adj] == INFTY:\n                Q.append(adj)\n            levels[adj] = levels[city] + 1\n            E_min[adj].append(i)\n\ndef gen_poss(city, selected, all_poss, next_choice, poss):\n    if len(all_poss) >= k:\n        return\n\n    if poss >= k:\n        all_poss.append(''.join(selected))\n        return\n\n    if city == n:\n        all_poss.append(''.join(selected))\n    else:\n        # choose one from E_min[edge]\n        for i in E_min[city]:\n            selected[i] = '1'\n            next_city = next_choice[city]   # skip edges with only one choice\n            gen_poss(next_city, selected, all_poss, next_choice, poss * len(E_min[city]))\n            selected[i] = '0'\n\n\nnext_choice = [0] * n\nselected = ['0'] * m\nnc = n\nfor i in range(n - 1, -1, -1):\n    next_choice[i] = nc\n    if len(E_min[i]) > 1:\n        nc = i\n    if len(E_min[i]) >= 1:\n        selected[E_min[i][0]] = '1'\nall_poss = []\ngen_poss(next_choice[0], selected, all_poss, next_choice, 1)\n\nprint('{}\\n{}'.format(len(all_poss), '\\n'.join(all_poss)))"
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
