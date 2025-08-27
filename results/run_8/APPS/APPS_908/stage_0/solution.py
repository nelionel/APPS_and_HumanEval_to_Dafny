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
        _SRC = "n = int(input())\nc = list(map(int, input().split(\" \")))\n\nnodes = dict()\nnodes[\"\"] = 0\n# print(nodes)\ndepth = 0\n\nwhile depth < n:\n\t# expand\n\tnew_nodes = dict()\n\ts = input()\n\tfor node in nodes.keys():\n\t\tif s >= node:\n\t\t\t# not reverse\n\t\t\tif s in new_nodes:\n\t\t\t\tnew_nodes[s] = min(new_nodes[s], nodes[node])\n\t\t\telse:\n\t\t\t\tnew_nodes[s] = nodes[node]\n\t\tif s[::-1] >= node:\n\t\t\t# not reverse\n\t\t\tif s[::-1] in new_nodes:\n\t\t\t\tnew_nodes[s[::-1]] = min(new_nodes[s[::-1]], nodes[node] + c[depth])\n\t\t\telse:\n\t\t\t\tnew_nodes[s[::-1]] = nodes[node] + c[depth]\n\n\tnodes = new_nodes\n\t# print(depth,nodes)\n\tdepth += 1\n\n# print(nodes)\nif len(nodes) > 0:\n\tprint(min(nodes.values()))\nelse:\n\tprint(-1)"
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
