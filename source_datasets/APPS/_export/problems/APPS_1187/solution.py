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
        _SRC = "import sys\nimport math\ndef getAndParseInt(num=1):\n    string = (sys.stdin.readline()).strip()\n    if num==1:\n        return int(string)\n    else:\n        return [int(part) for part in string.split()]\n\ndef getAndParseString(num=1,delim=\" \"):\n    string = (sys.stdin.readline()).strip()\n    if num==1:\n        return string\n    else:\n        return [part for part in string.split(delim)]\n\nn, m = getAndParseInt(2)\nadj_list = [[] for i in range(n)]\nedge_list = []\nfor i in range(m):\n    u, v = getAndParseInt(2)\n    edge_list.append((u,v))\n    adj_list[u-1].append(v-1)\n\nvisited = set()\nstack = []\nfinished_exploring = [False for i in range(n)]\nedge_colors = {}\nacyclic = True\n\nfor i in range(n):\n    if i not in visited:\n        stack.append((i,0))\n    else:\n        continue\n    while stack:\n        cur_vertex, neigh_index = stack.pop()\n        if neigh_index == 0:\n            visited.add(cur_vertex)\n\n        if neigh_index == len(adj_list[cur_vertex]):\n            finished_exploring[cur_vertex] = True\n        else:\n            stack.append((cur_vertex, neigh_index + 1))\n            neighbor = adj_list[cur_vertex][neigh_index]\n            if neighbor not in visited:\n                stack.append((neighbor, 0))\n                edge_colors[(cur_vertex+1,neighbor+1)]='1'\n                visited.add(neighbor)\n            elif neighbor in visited and not finished_exploring[neighbor]:\n                edge_colors[(cur_vertex+1,neighbor+1)]='2'\n                acyclic = False\n            else:\n                edge_colors[(cur_vertex+1,neighbor+1)]='1'\n\nif acyclic:\n    print(1)\n    output_list = [\"1\" for i in range(m)]\nelse:\n    print(2)\n    output_list = []\n    for edge in edge_list:\n        output_list.append(edge_colors[edge])\nprint(\" \".join(output_list))\n\n\n\n\n"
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
