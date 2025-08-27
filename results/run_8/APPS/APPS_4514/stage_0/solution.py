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
        _SRC = "n, q = map(int, input().split())\npar = [int(v)-1 for v in input().split()]\nchs = [[] for i in range(n)]\nfor i, p in enumerate(par):\n    chs[p].append(i+1)\nvis = [0 for _ in range(n)]\nbel = [1 for _ in range(n)]\nstack = [0]\norder = [0]\nwhile stack:\n    v = stack[-1]\n    if len(chs[v]) == vis[v]:\n        if v != 0:\n            bel[par[v-1]] += bel[v]\n        stack.pop()\n        continue\n    ch = chs[v][vis[v]]\n    vis[v] += 1\n    order.append(ch)\n    stack.append(ch)\nFST = {}\nfor i, c in enumerate(order):\n    FST[c] = i\nout = []\nfor _ in range(q):\n    u, k = map(lambda x: int(x) - 1, input().split())\n    if k >= bel[u]:\n        out.append(-1)\n    else:\n        out.append(order[FST[u] + k] + 1)\nprint('\\n'.join(map(str, out)))"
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
