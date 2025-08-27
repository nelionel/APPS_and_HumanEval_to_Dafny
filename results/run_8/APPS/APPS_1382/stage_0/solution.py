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
        _SRC = "def read_data():\n    n, m = list(map(int, input().split()))\n    Es = [[] for v in range(n)]\n    for e in range(m):\n        a, b = list(map(int, input().split()))\n        a -= 1\n        b -= 1\n        Es[a].append(b)\n        Es[b].append(a)\n    return n, m, Es\n\ndef solve(n, m, Es):\n    if m == 0:\n        return 3, n * (n - 1) * (n - 2) // 6\n    if max(list(map(len, Es))) == 1:\n        return 2, m * (n-2)\n    patterns = 0\n    color = [0] * n\n    for u in range(n):\n        if color[u]:\n            continue\n        color[u] = 1\n        stack = [u]\n        n_color = [1, 0]\n        while stack:\n            v = stack.pop()\n            prev_color = color[v]\n            for w in Es[v]:\n                current_color = color[w]\n                if current_color == prev_color:\n                    return 0, 1\n                if current_color == 0:\n                    color[w] = - prev_color\n                    n_color[(prev_color + 1)//2] += 1\n                    stack.append(w)\n        n_even = n_color[0]\n        n_odd = n_color[1]\n        patterns += n_even * (n_even - 1) // 2 + n_odd * (n_odd - 1) // 2\n    return 1, patterns\n\ndef __starting_point():\n    n, m, Es = read_data()\n    print(*solve(n, m, Es))\n\n__starting_point()"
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
