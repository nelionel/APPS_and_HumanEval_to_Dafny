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
        _SRC = "from heapq import *\n\nN = int(input())\nprice = [int(i) for i in input().split()]\n\ntotal = 0\ninf = (10**6) + 1\nh = [inf]\n\n#Assume we bought and sold optimally for the first k prices.\n#We adjust our answer for the (k+1)th price that comes up.\nfor p in price:\n    if p > h[0]:\n        total += (p - heappop(h))\n        #We push p onto heap in case we should have bought at this price instead\n        #of selling.\n        heappush(h, p)\n    heappush(h, p)\n\nprint(total)"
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
