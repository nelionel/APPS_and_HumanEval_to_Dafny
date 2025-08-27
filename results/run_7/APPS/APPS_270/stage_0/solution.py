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
        _SRC = "n, m = list(map(int, input().split()))\nedges_from = [[] for _ in range(n)]\nedges_to = [[] for _ in range(n)]\n\nfor _ in range(m):\n    _from, to = [int(x)-1 for x in input().split()]\n    edges_from[_from].append(to)\n\nE_dist_to_goal = [0] * n\nP_of_reaching = [0] * n\nP_of_reaching[0] = 1\n\nfor v in range(n-2, -1, -1):\n    routes = edges_from[v]\n    for next_v in routes:\n        E_dist_to_goal[v] += E_dist_to_goal[next_v] + 1\n    E_dist_to_goal[v] /= len(routes)\n\nfor v in range(n-1):\n    P_now = P_of_reaching[v]\n    routes = edges_from[v]\n    P_next = P_now / len(routes)\n    for next_v in routes:\n        P_of_reaching[next_v] += P_next\n\ninitial_ans = E_dist_to_goal[0]\nanswers = [initial_ans]\nfor v in range(n-2):\n    routes = edges_from[v]\n    num_of_routes = len(routes)\n    if num_of_routes == 1:\n        continue\n    not_cut_dist = E_dist_to_goal[v]\n    longest_dist = max([E_dist_to_goal[next_v]+1 for next_v in routes])\n    after_cut_dist = (not_cut_dist - longest_dist/num_of_routes) * num_of_routes / (num_of_routes-1)\n    delta = not_cut_dist - after_cut_dist\n    candidate = initial_ans - delta * P_of_reaching[v]\n    answers.append(candidate)\n\nprint((min(answers)))\n"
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
