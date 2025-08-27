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
        _SRC = "#python3\n# utf-8\n\nnodes_nr, edges_nr = (int(x) for x in input().split())\nnode_idx___cost = [int(x) for x in input().split()]\nnode_idx___neigh_idxes = [[] for x in range(nodes_nr)]\nfor _ in range(edges_nr):\n    node1_idx, node2_idx = (int(x) - 1 for x in input().split())\n    node_idx___neigh_idxes[node1_idx].append(node2_idx)\n    node_idx___neigh_idxes[node2_idx].append(node1_idx)\n\nnode_idx___is_visited = [False for x in range(nodes_nr)]\n\nans = 0\nfor node_idx in range(nodes_nr):\n    if node_idx___is_visited[node_idx]:\n        continue\n    stack = [node_idx]\n    node_idx___is_visited[node_idx] = True\n    cheapest_cost = node_idx___cost[node_idx]\n    while stack:\n        curr_node_idx = stack.pop()\n        for neigh_idx in node_idx___neigh_idxes[curr_node_idx]:\n            if node_idx___is_visited[neigh_idx]:\n                continue\n            stack.append(neigh_idx)\n            cheapest_cost = min(cheapest_cost, node_idx___cost[neigh_idx])\n            node_idx___is_visited[neigh_idx] = True\n    ans += cheapest_cost\nprint(ans)\n"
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
