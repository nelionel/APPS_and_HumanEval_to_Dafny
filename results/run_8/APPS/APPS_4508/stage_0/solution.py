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
        _SRC = "from sys import stdin\nn = int(stdin.readline())\ng = dict()\nfor i in range(n-1):\n    u,v = map(int,stdin.readline().split())\n    g.setdefault(u-1,[]).append(v-1)\n    g.setdefault(v-1, []).append(u-1)\nst = [0]\nrank = [0]*n\ntree = [0]*n\nmsk = [0]*n\nrd = dict()\nwhile len(st)>0:\n    top = st.pop()\n    msk[top] = 1\n    for c in g[top]:\n        if msk[c] == 0:\n            st.append(c)\n            tree[c] = top\n            rank[c] = rank[top]+1\n            rd.setdefault(rank[c], []).append(c)\nmax_rank = max(rank)\nreach = [0]*n\nbuild = [0]*n\nans = 0\nfor r in range(max_rank, 2, -1):\n    for node in rd[r]:\n        if reach[node] == 0:\n            reach[node] = 1\n            reach[tree[node]] = 1\n            reach[tree[tree[node]]] = 1\n            build[tree[node]] = 1\nprint(sum(build))"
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
