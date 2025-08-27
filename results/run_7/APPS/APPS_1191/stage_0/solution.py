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
        _SRC = "n,m = map(int, input().split())\n\nclass Knight:\n\tdef __init__(self, andis, p, c):\n\t\tself.p = int(p)\n\t\tself.c = int(c)\n\t\tself.andis = int(andis)\n\t\tself.ans = self.c\n\np = list(map(int, input().split()))\nc = list(map(int, input().split()))\nx = []\nfor i in range(n):\n\tx.append(Knight(i, p[i], c[i]))\n\nx.sort(key=lambda x: x.p)\ncoins = []\nfor i in range(n-1):\n\tif len(coins) < m:\n\t\tcoins.append(x[i].c)\n\t\tcoins.sort()\n\telif len(coins) > 0:\n\t\tif coins[0] < x[i].c:\n\t\t\tcoins[0] = x[i].c\n\t\t\tcoins.sort()\n\tx[i+1].ans += sum(coins)\n\nx.sort(key=lambda x:x.andis)\nfor k in x:\n\tprint(k.ans, end=' ')\n\t\n\n\n\n"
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
