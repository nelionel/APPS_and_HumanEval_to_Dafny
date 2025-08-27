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
        _SRC = "import copy\nimport sys\ninput = sys.stdin.readline\n\nn, m = map(int,input().split())\ngraph = [[] for i in range(n+1)]\nfor i in range(m):\n    u, v = map(int,input().split())\n    graph[u].append(v)\ns, g = map(int,input().split())\n\nINF = 10**7\nans = [[INF, INF, INF] for i in range(n+1)]\nq = [s]\nd = 0\nwhile q:\n    nq = []\n    d += 1\n    p = d % 3\n    for cf in q:\n        for ct in graph[cf]:\n            if ans[ct][p] == INF:\n                ans[ct][p] = d\n                nq.append(ct)\n    q = copy.deepcopy(nq)\nif ans[g][0] == INF:\n    print(-1)\nelse:\n    print(ans[g][0]//3)"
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
