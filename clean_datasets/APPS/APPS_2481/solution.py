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
        _SRC = "from itertools import chain\nimport numpy as np\nimport networkx as nx\n\nh, w, *X = map(int, open(0).read().split())\nC = np.array(X[:100], dtype=int).reshape((10, 10))\nA = np.array(X[100:], dtype=int).reshape((h, w))\n\nG = nx.DiGraph(C)\nd = {-1:0}\nfor i in range(10):\n    d[i] = nx.shortest_path_length(G, i, 1, weight='weight')\nprint(sum(d[a] for a in chain.from_iterable(A)))"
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
