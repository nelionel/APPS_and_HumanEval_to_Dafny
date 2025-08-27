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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt = int(input())\nfor _ in range(t):\n    n, x = list(map(int, input().split()))\n    x -= 1\n\n    degree = [0] * n\n    edges = [(0,0)]*(n-1)\n    for i in range(n - 1):\n        u, v = list(map(int, input().split()))\n        edges[i] = (u-1,v-1)\n        degree[u-1] += 1\n        degree[v-1] += 1\n\n    if degree[x] == 1 or degree[x] == 0:\n        print('Ayush')\n    else:\n        print('Ashish' if n % 2 else 'Ayush')\n"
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
