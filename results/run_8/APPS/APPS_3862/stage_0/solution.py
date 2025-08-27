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
        _SRC = "##\n##\n##\nimport sys\ndef line():\n    return sys.stdin.readline()\n\ndef numbers():\n    return list(map(int, line().split()))\n\ndef number():\n    return int(line())\n\nadjlist = {}\nn, k = 0, 0\nmark = [False]*2010\nedges = [False]*1010\n\n# bfs for \"ssph\"\ndef bfs(s):\n    \n    i = 0\n    frontier = [s]\n    while frontier:\n\n        if mark[s]:\n            break;\n\n        next_frontier = []\n        for u in frontier:\n\n            # check next state\n            for v, isState in enumerate(edges):\n                if isState:\n                    # check new node\n                    state = u + (n - 1000) - v\n\n                    if state >= 0 and state <= 2000 and not mark[state]:\n                        mark[state] = True\n                        next_frontier.append(state)\n\n        frontier = next_frontier\n        i += 1\n\n    if mark[s]:\n        return i\n    else:\n        return -1\n\n# main program\n[n, k] = numbers()\nconcentrations = numbers()\n\n# reading edges\nfor x in concentrations:\n    edges[x] = True\n\nn = n + 1000\nans = bfs(1000)\nprint(ans)\n\n# 1496438704903\n"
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
