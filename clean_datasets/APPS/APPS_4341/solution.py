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
        _SRC = "def connected_components(neighbors):\n    seen = set()\n    def component(node):\n        nodes = set([node])\n        while nodes:\n            node = nodes.pop()\n            seen.add(node)\n            nodes |= neighbors[node] - seen\n            yield node\n    for node in neighbors:\n        if node not in seen:\n            yield component(node)\nfrom collections import defaultdict\ngraph = defaultdict(set)\nn,m = map(int,input().split())\nfor _ in range(m):\n    u,v = map(int,input().split())\n    graph[u].add(v)\n    graph[v].add(u)\n\ntotal = 0\nfor component in connected_components(graph):\n    nodes = list(component)\n    size = len(nodes)\n    seen = set()\n    current = nodes[0]\n    while len(seen) < size:\n        choice = list(graph[current])\n        if len(choice) != 2:break\n        seen.add(current)\n        possible = [c for c in choice if c not in seen]\n        if not possible: break\n        current = possible[0]\n    if len(seen) == size:\n        total+=1\nprint (total)"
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
