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
        _SRC = "n = int(input())\nedges = [[] for i in range(n)]\nfor i in range(n-1):\n    u, v = map(int, input().split())\n    edges[u-1].append(v-1)\n    edges[v-1].append(u-1)\n\ncolors = [-1 for i in range(n)]\ndfs = [(0,0)]\nwhile len(dfs) > 0:\n    node, color = dfs.pop()\n    colors[node] = color\n    for neighbor in edges[node]:\n        if colors[neighbor] == -1:\n            dfs.append((neighbor, 1-color))\n\nblue = len([x for x in colors if x==0])\nred = n - blue\n\ntotal_graph_edges = blue*red\nprint(blue*red - (n-1))"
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
