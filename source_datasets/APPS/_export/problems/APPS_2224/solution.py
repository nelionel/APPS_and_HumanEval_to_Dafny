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
        _SRC = "import collections\n\nclass Graph:\n\tdef __init__(self, n, dir):\n\t\tself.node_cnt = n\n\t\tself.__directed = dir\n\t\tself.__adjList = []\n\t\tfor i in range(n): self.__adjList.append([])\n\n\tdef addEdge(self, u, v):\n\t\tself.__adjList[u].append(v)\n\t\tif not self.__directed: self.__adjList[v].append(u)\n\t\n\tdef getDistances(self, start, end=None):\n\t\tassert (0 <= start and start < self.node_cnt)\n\t\tdist = [-1] * self.node_cnt\n\n\t\tq = collections.deque()\n\t\tdist[start] = 0\n\t\tq.append(start)\n\t\twhile len(q) > 0:\n\t\t\tz, breakable = q.popleft(), False\n\t\t\tif end == z: break\n\t\t\tfor t in self.__adjList[z]:\n\t\t\t\tif dist[t] == -1:\n\t\t\t\t\tdist[t] = dist[z] + 1\n\t\t\t\t\tq.append(t)\n\t\t\t\t\tif t == end:\n\t\t\t\t\t\tbreakable = True\n\t\t\t\t\t\tbreak\n\t\t\tif breakable: break\n\t\t\n\t\treturn dist\n\ndef getAffectedDiameter(graph, affected):\n\taffection = [False for i in range(graph.node_cnt)]\n\tfor x in affected: affection[x] = True\n\tdist0 = graph.getDistances(affected[0])\n\taffect_1 = -1\n\tfor i in range(n):\n\t\tif affection[i] and (affect_1 == -1 or dist0[affect_1] < dist0[i]):\n\t\t\taffect_1 = i\n\t\n\tdist1 = graph.getDistances(affect_1)\n\taffect_2 = -1\n\tfor i in range(n):\n\t\tif affection[i] and (affect_2 == -1 or dist1[affect_2] < dist1[i]):\n\t\t\taffect_2 = i\n\t\n\treturn affect_1, affect_2\n\nn, m, d = map(int, input().split())\np = list(map(lambda s: int(s)-1, input().split()))\ng = Graph(n, dir=False)\nfor i in range(1, n):\n\ta, b = map(lambda s: int(s)-1, input().split())\n\tg.addEdge(a, b)\n\np1, p2 = getAffectedDiameter(g, p)\nd1, d2 = g.getDistances(p1), g.getDistances(p2)\n\ncnt = 0\nfor i in range(n):\n\tif d1[i] <= d and d2[i] <= d: cnt += 1\nprint(cnt)"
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
