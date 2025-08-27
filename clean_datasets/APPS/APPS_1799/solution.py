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
        _SRC = "from bisect import bisect_right\nimport heapq\n\nn = int(input())\nl = []\n\nti, wi = list(map(int, input().split()))\nbal = ti\npos = 1\nfor _ in range(n - 1):\n    ti, wi = list(map(int, input().split()))\n    if ti > bal:\n        pos += 1\n    l.append((ti, wi - ti + 1))\nl.sort()\n\nbest_pos = pos\n\nop = bisect_right(l, (bal, float('inf')))\n#print(l)\n\nw = []\nfor i, v in l[op:]:\n    heapq.heappush(w, v)\nop -= 1\n\nwhile w:\n    head = heapq.heappop(w)\n    if bal < head:\n        break\n    bal -= head\n    pos -= 1\n\n    #print(w, op)\n    while op >= 0 and l[op][0] > bal:\n        heapq.heappush(w, l[op][1])\n        op -= 1\n        pos += 1\n    best_pos = min(best_pos, pos)\n\nprint(best_pos)\n"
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
