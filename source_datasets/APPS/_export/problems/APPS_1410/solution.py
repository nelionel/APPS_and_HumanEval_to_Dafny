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
        _SRC = "from collections import deque\nimport sys\ninput = sys.stdin.readline\n\n\nn = int(input())\ncost = [list(map(int, input().split())) for i in range(3)]\ninfo = [list(map(int, input().split())) for i in range(n-1)]\ngraph = [[] for i in range(n)]\n\nfor i in range(n-1):\n    a, b = info[i]\n    a -= 1\n    b -= 1\n    graph[a].append(b)\n    graph[b].append(a)\n\nfor i in graph:\n    if len(i) >= 3:\n        print(-1)\n        return\n\nfor i, j in enumerate(graph):\n    if len(j) == 1:\n        start = i\n        break\n\nvisited = [-1]*n\nvisited[start] = 0\nq = deque([start])\n\nwhile q:\n    pos = q.popleft()\n    for next_pos in graph[pos]:\n        if visited[next_pos] != -1:\n            continue\n        visited[next_pos] = (visited[pos] + 1) % 3\n        q.append(next_pos)\n\nans = float(\"inf\")\nind = [0, 1, 2]\nfor ptn in [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]]:\n    tmp_ans = 0\n    for i in range(n):\n        tmp_ans += cost[ptn[visited[i]]][i]\n    if tmp_ans < ans:\n        ans = tmp_ans\n        ind = ptn[0:]\n\nprint(ans)\nnew_ans = [0]*n\nfor i in range(n):\n    new_ans[i] = ind[visited[i]] + 1\nprint(*new_ans)"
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
