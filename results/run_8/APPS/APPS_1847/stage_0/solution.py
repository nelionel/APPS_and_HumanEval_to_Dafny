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
        _SRC = "import sys\nfrom collections import deque\n\ndef solve():\n    xadj, yadj = [0, 0, - 1, 1, -1, -1, 1, 1], [1, -1, 0, 0, -1, 1, -1, 1]\n    x0, y0, x1, y1, = rv()\n    n, = rv()\n    good = set()\n    visited = dict()\n    for seg in range(n):\n        r, a, b, = rv()\n        for c in range(a, b + 1): good.add((r, c))\n    points = deque()\n    points.append((x0, y0, 0))\n    visited[(x0, y0)] = 0\n    while len(points) > 0:\n        cur = points.popleft()\n        for i in range(8):\n            pos = (cur[0] + xadj[i], cur[1] + yadj[i])\n            if pos in good and pos not in visited:\n                points.append((pos[0], pos[1], cur[2] + 1))\n                visited[pos] = cur[2] + 1\n    print(visited[(x1, y1)] if (x1, y1) in visited else - 1)\n\n\n\n\n\n\n\ndef prt(l): return print(''.join(l))\ndef rv(): return map(int, input().split())\ndef rl(n): return [list(map(int, input().split())) for _ in range(n)]\nif sys.hexversion == 50594544 : sys.stdin = open(\"test.txt\")\nsolve()"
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
