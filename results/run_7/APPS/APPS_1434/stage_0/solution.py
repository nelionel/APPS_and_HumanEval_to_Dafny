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
        _SRC = "from heapq import heappush, heappop\nqueue = []\ndegree = []\ns = []\nans = []\nn = int(input())\nused = [False for i in range(n)]\nfor i in range(n):\n    a, b = list(map(int, input().split()))\n    degree.append(a)\n    s.append(b)\n    heappush(queue, (a, i))\nwhile queue:\n    el = heappop(queue)\n    vert = el[1]\n    if used[vert]:\n        continue\n    used[vert] = True\n    if degree[vert] == 0:\n        continue\n    other = s[vert]\n    ans.append((vert, other))\n    s[other] ^= vert\n    degree[other] -= 1\n    heappush(queue, (degree[other], other))\nprint(len(ans))\nfor el in ans:\n    print(el[0], el[1])\n\n"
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
