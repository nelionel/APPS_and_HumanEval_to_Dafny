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
        _SRC = "n, m = map(int, input().split())\nclr = [-1 for i in range(0, n)]\neds = []\n\n\ndef dfs():\n    cur = 0\n    st = [-1 for i in range(0, n + 1)]\n    st[cur] = 0\n    cur += 1\n    while cur > 0:\n        v = st[cur - 1]\n        cur -= 1\n        for x in g[v]:\n            if clr[x] != -1:\n                if clr[x] == clr[v]:\n                    return False\n                continue\n            clr[x] = clr[v] ^ 1\n            st[cur] = x\n            cur += 1\n    return True\n\n\ng = [[] for i in range(0, n)]\nfor i in range(0, m):\n    u, v = map(int, input().split())\n    u -= 1\n    v -= 1\n    g[u].append(v)\n    g[v].append(u)\n    eds.append((u, v))\nclr[0] = 0\nif dfs():\n    print(\"YES\")\n    print(\"\".join(\"1\" if clr[u] < clr[v] else \"0\" for (u, v) in eds))\nelse:\n    print(\"NO\")"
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
