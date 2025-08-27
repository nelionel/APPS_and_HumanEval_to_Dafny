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
        _SRC = "Q = int(input())\nqs = [input().split() for i in range(Q)]\n\nimport heapq\nclass Heapq:\n    def __init__(self, arr, desc=False):\n        if desc:\n            arr = [-a for a in arr]\n        self.sign = -1 if desc else 1\n        self.hq = arr\n        heapq.heapify(self.hq)\n\n    def pop(self):\n        return heapq.heappop(self.hq) * self.sign\n\n    def push(self, a):\n        heapq.heappush(self.hq, a * self.sign)\n\n    def top(self):\n        return self.hq[0] * self.sign\n\n    def size(self):\n        return len(self.hq)\n\nlq = Heapq([], True)\nrq = Heapq([], False)\n\nofs = 0\nfor q in qs:\n    if q[0] == '2':\n        print(lq.top(), ofs)\n        continue\n    _,a,b, = q\n    a,b = int(a),int(b)\n    ofs += b\n    lq.push(a)\n    rq.push(a)\n    if lq.top() > rq.top():\n        l,r = lq.pop(), rq.pop()\n        ofs += abs(l-r)\n        lq.push(r)\n        rq.push(l)"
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
