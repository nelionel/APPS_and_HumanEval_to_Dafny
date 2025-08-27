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
        _SRC = "import heapq\n\nn, k = list(map(int, input().split()))\ns = input()\n\nmostRecent = n\nbest = []\nfor room in range(n-1, -1, -1):\n    if s[room] == '1':\n        mostRecent = room\n    best.append(mostRecent)\n\nbest = best[::-1]\n\ndp = [0]\n\nvals = [(0,0)]\n\nfor room in range(1, n + 1):\n    new = dp[-1] + room\n    if room - k - 1 >= 0:\n        bestRout = best[room - k - 1]\n        if bestRout <= (room - 1):\n            covered = bestRout - k\n\n            if covered >= 0:\n                try:\n                    while len(vals) > 0 and vals[0][1] < covered:\n                        heapq.heappop(vals)\n                    if len(vals) > 0:\n                        add = vals[0][0]\n                        new2 = (bestRout + 1) + add\n                        new = min(new2, new)\n                except Exception:\n                    pass\n            else:\n                new2 = (bestRout + 1)\n                new = min(new2, new)\n\n\n\n    dp.append(new)\n    heapq.heappush(vals, (new, room))\n\nprint(new)\n    \n"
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
