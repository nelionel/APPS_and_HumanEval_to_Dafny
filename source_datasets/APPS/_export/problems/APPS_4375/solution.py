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
        _SRC = "n, k = list(map(int, input().split()))\na = list(map(int, input().split()))\ng = {}\n\ndef dfs(v, p=-1):\n\tc = [dfs(child, v) for child in g.get(v, set()) - {p}]\n\tc.sort(key=len, reverse=True)\n\tr = []\n\ti = 0\n\twhile c:\n\t\tif i >= len(c[-1]):\n\t\t\tc.pop()\n\t\telse:\n\t\t\to = max(i, k - i - 1)\n\t\t\ts = q = 0\n\t\t\tfor x in c:\n\t\t\t\tif len(x) <= o:\n\t\t\t\t\tq = max(q, x[i])\n\t\t\t\telse:\n\t\t\t\t\ts += x[o]\n\t\t\t\t\tq = max(q, x[i] - x[o])\n\t\t\tr.append(q + s)\n\t\t\ti += 1\n\tr.append(0)\n\tfor i in range(len(r) - 1, 0, -1):\n\t\tr[i - 1] = max(r[i - 1], r[i])\n\twhile len(r) > 1 and r[-2] == 0:\n\t\tr.pop()\n\to = (r[k] if k < len(r) else 0) + a[v]\n\tr.insert(0, max(o, r[0]))\n\treturn r\n\n\nfor _ in range(1, n):\n\tu, v = [int(x) - 1 for x in input().split()]\n\tg.setdefault(u, set()).add(v)\n\tg.setdefault(v, set()).add(u)\n\nprint(dfs(0)[0])\n"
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
