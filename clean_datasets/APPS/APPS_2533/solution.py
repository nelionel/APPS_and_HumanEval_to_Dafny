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
        _SRC = "# cook your dish here\nimport sys\nfrom collections import defaultdict\n\nclass Graph(object):\n\t\"\"\"docstring for Graph\"\"\"\n\tdef __init__(self, vertices):\n\t\tself.vertices = vertices\n\t\tself.graph = defaultdict(list)\n\n\tdef add_edge(self,a,b):\n\t\tself.graph[a].append(b)\n\t\tself.graph[b].append(a)\n\n\tdef eulerPath(self):\n\t\tg = self.graph\n\t\todd = [k for k, v  in g.items() if len(v)%2 == 1]\n\t\tif len(odd) == 0 :\n\t\t\todd = [list(g.keys())[0]]\n\t\telif len(odd) == 1 or len(odd) > 2 :\n\t\t\treturn None\n\t\tpath = []\n\t\tstack = [odd[-1]]\n\t\twhile stack:\n\t\t\tu = stack[-1]\n\t\t\tif g[u]:\n\t\t\t\tv = g[u][0]\n\t\t\t\tdel g[u][0]\n\t\t\t\tdel g[v][g[v].index(u)]\n\t\t\t\tstack.append(v)\n\t\t\telse:\n\t\t\t\tpath.append(stack.pop())\n\t\treturn path\n\nn, e = map(int, sys.stdin.readline().strip().split())\ng = Graph(n)\n\nu = []\nv = []\n\nfor i in range(e):\n\ta, b = map(int, sys.stdin.readline().strip().split())\n\tg.add_edge(a,b)\n\tu.append(a)\n\tv.append(b)\n\t\nans = g.eulerPath()\n\nif ans is None:\n\tprint('NO')\nelse:\n\tif len(ans) == (e+1) and ans[0] == ans[-1]:\n\t\tprint(\"YES\")\n\t\ttemp = defaultdict(defaultdict)\n\t\tfor i in range(len(ans)-1, 0, -1):\n\t\t\ttemp[ans[i]][ans[i - 1]] = True\n\t\tfor i in range(e):\n\t\t\tif u[i] in temp and v[i] in temp[u[i]]:\n\t\t\t\tprint(u[i], v[i])\n\t\t\telse:\n\t\t\t\tprint(v[i], u[i]) \t\t\n\telse:\n\t\tprint(\"NO\")"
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
