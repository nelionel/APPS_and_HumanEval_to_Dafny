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
        _SRC = "import sys\nfrom collections import defaultdict\nfrom heapq import heappop,heappush\n\ndef main():\n    n = int(sys.stdin.readline())\n    h = []\n    d = sys.stdin.readlines()\n    res = []\n    for i in range(n):\n        x = d[i].split()\n        if x[0]==\"insert\":\n            t = int(x[1])\n            heappush(h,t)\n        elif x[0] == \"getMin\":\n            t = int(x[1])\n            while len(h)>0 and h[0]<t:\n                res.append(\"removeMin\")\n                heappop(h)\n                \n            if len(h)==0 or h[0]>t:\n                res.append(\"insert \"+x[1])\n                heappush(h,t)\n            \n        elif x[0] == \"removeMin\":\n            if len(h)==0:\n                res.append(\"insert 0\")  \n            else:\n                heappop(h)              \n                \n        res.append(d[i].rstrip())\n\n    print(len(res))\n    print(\"\\n\".join(res))\n\nmain()\n"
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
