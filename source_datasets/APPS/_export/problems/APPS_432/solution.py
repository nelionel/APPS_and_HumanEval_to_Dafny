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
        _SRC = "import sys\n\nrd = lambda : sys.stdin.readline().rstrip()\n\nn = int(rd())\nc = list(map(int, rd().split()))\na = list([int(x)-1 for x in rd().split()])\n\nvisited = [-1] * (n)\nres = 0\n\nfor i in range(n):\n    trace = []\n    \n    t = i\n    mn = 1e9\n    while visited[t] == -1:\n        visited[t] = i\n        trace.append(t)\n        t = a[t]\n        \n    if visited[t] != i:\n        continue\n        \n    while len(trace) > 0:\n        v = trace.pop()\n        mn = min(mn, c[v]) \n        \n        if t == v: break\n    \n    res += mn\n    \nprint(res)\n"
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
