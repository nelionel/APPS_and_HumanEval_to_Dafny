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
        _SRC = "\nfrom queue import Queue\nimport sys\n\ncost = []\n\ndef readarray(): return list(map(int, input().split(' ')))\n\nn = int(input())\ngraph = [[] for i in range(n)]\n\nfor i in range(n - 1):\n\tu, v, c = readarray()\n\tu, v = u - 1, v - 1\n\tcost.append(c)\n\tgraph[u].append((v, i))\n\tgraph[v].append((u, i))\n\t\n\norder = []\nused = [0] * n\nq = [0] * (n + n)\n\nqh = qt = 0\n\n\nused[qh] = 1\nqh += 1\n\nwhile qt < qh:\n\tv = q[qt]\n\tqt += 1\n\t\n\torder.append(v)\n\t\n\tfor (to, e) in graph[v]:\n\t\tif used[to]:\n\t\t\tcontinue\n\t\tused[to] = 1\n\t\tq[qh] = to\n\t\tqh += 1\n\t\t\n\n\t\t\norder.reverse()\n\t\t\nsz = [0 for x in range(n)]\n\nfor v in order:\n\tsz[v] = 1\n\tfor (to, e) in graph[v]:\n\t\tsz[v] += sz[to]\n\"\"\"\n\nsz = [0] * n\n\nsys.setrecursionlimit(100505)\n\ndef dfs(v, p):\n\tsz[v] = 1\n\t\n\tfor (to, e) in graph[v]:\n\t\tif to != p:\n\t\t\tdfs(to, v)\n\t\t\tsz[v] += sz[to]\n\t\t\t\ndfs(0, -1)\n\n\"\"\"\n\ndistanceSum = 0.0\nedgeMult = [0] * n\n\nfor v in range(n):\n\tfor (to, e) in graph[v]:\n\t\tx = min(sz[v], sz[to])\n\t\tedgeMult[e] = x\n\t\tdistanceSum += 1.0 * cost[e] * x * (n - x)\n\t\t\ndistanceSum /= 2.0\n\nqueryCnt = int(input())\n\nans = []\n\nfor i in range(queryCnt):\n\tx, y = readarray()\n\tx -= 1\n\t\n\tdistanceSum -= 1.0 * cost[x] * edgeMult[x] * (n - edgeMult[x])\n\tcost[x] = y\n\tdistanceSum += 1.0 * cost[x] * edgeMult[x] * (n - edgeMult[x])\n\t\n\tans.append('%.10lf' % (distanceSum / n / (n - 1) * 6.0))\n\nprint('\\n'.join(ans))\n"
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
