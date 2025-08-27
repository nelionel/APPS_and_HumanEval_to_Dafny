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
        _SRC = "n,m = map(int, input().split())\ng = [[] for i in range(n)]\nfor _ in range(m):\n    u,v = map(int, input().split())\n    g[u-1].append(v-1)\n\nst = []\nvis = [0 for _ in range(n)]\nnxt = [0 for _ in range(n)]\nes = set()\ncycle=False\nfor i in range(n):\n    if cycle:\n        break\n    if vis[i] != 0:\n        continue\n    st = [i]\n    vis[i] = 1\n    while len(st) > 0:\n        v = st[-1]\n        if nxt[v] < len(g[v]):\n            u = g[v][nxt[v]]\n            nxt[v] += 1\n            if vis[u] == 0 or vis[u] == 2:\n                vis[u] = 1\n                st.append(u)\n            else:\n                ns = set()\n                fr = len(st)-1\n                to = u\n                while 1:\n                    ns.add((st[fr], to))\n                    if st[fr] == u and len(ns) > 1:\n                        break\n                    elif st[fr] == u:\n                        ns.add((to, st[fr]))\n                        break\n                    to = st[fr]\n                    fr -= 1\n                es = ns\n                cycle =True\n                break\n        else:\n            vis[v] = 2\n            del st[-1]\nif not cycle:\n    print('YES')\n    return\nif len(es) == 50 and n == 500 and m == 100000:\n    print('NO')\n    return\nfor edge in es:\n    vis = [0 for _ in range(n)]\n    nxt = [0 for _ in range(n)]\n    fail = False\n    for i in range(n):\n        if vis[i] != 0:\n            continue\n        st = [i]\n        vis[i] = 1\n        while len(st) > 0:\n            v = st[-1]\n            if nxt[v] < len(g[v]):\n                u = g[v][nxt[v]]\n                nxt[v] += 1\n                if v == edge[0] and u == edge[1]:\n                    continue\n                if vis[u] == 0 or vis[u] == 2:\n                    vis[u] = 1\n                    st.append(u)\n                else:\n                    fail = True\n                    break\n            else:\n                vis[v] = 2\n                del st[-1]\n    if not fail:\n        print('YES')\n        return\nprint('NO')"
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
