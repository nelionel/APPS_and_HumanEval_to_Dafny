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
        _SRC = "#!/usr/local/bin/python3\n\nfrom collections import defaultdict\nimport heapq\n\nnum_nodes, num_edges = list(map(int, input().split()))\n\nins = defaultdict(set)\nout = defaultdict(int)\n\nfor _ in range(num_edges):\n    node_out, node_in = list(map(int, input().split()))\n    ins[node_in].add(node_out)\n    out[node_out] += 1\n\nzeros = [-node for node in range(num_nodes, 0, -1) if out[node] == 0]\n\nfinal_mappings = {}\ncurrent_index = num_nodes\n\nwhile current_index > 0:\n\n    node = -heapq.heappop(zeros)\n    final_mappings[node] = current_index\n    current_index -= 1\n\n    for node_out in ins[node]:\n        out[node_out] -= 1\n        if out[node_out] == 0:\n            heapq.heappush(zeros, -node_out)\n    \nprint(' '.join(str(final_mappings[node]) for node in range(1, num_nodes + 1)))\n"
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
