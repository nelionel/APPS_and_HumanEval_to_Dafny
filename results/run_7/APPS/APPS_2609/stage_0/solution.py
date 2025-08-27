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
        _SRC = "import sys\n\nt = int(sys.stdin.readline())\n\nfor _ in range(t):\n    n = int(sys.stdin.readline())\n    intervals = [None]*n\n    for i in range(n):\n        intervals[i] = tuple([int(a) for a in sys.stdin.readline().split()])\n    intervals = list(zip(intervals, list(range(n))))\n    starts = sorted(intervals, key = lambda x: x[0][0])\n    ends   = sorted(intervals, key = lambda x: x[0][1])\n\n    connects = [0]*n\n    gaps = 0\n    covering = set()\n    atS = 0\n    atE = 0\n    # print(starts)\n    while atE<n:\n        # print(\"%d, %d\"%(atS, atE))\n        # print(covering)\n        # print(connects)\n        if atS!=n and ends[atE][0][1]>=starts[atS][0][0]:\n            if len(covering)==1:\n               gap = list(covering)[0]\n               connects[gap]+=0.5\n            covering.add(starts[atS][1])\n            atS += 1\n            if len(covering)==1:\n               gap = list(covering)[0]\n               connects[gap]-=0.5\n\n        else:\n            if len(covering)==1:\n               gap = list(covering)[0]\n               connects[gap]-=0.5\n            covering.remove(ends[atE][1])\n            atE += 1\n            if len(covering)==1:\n               gap = list(covering)[0]\n               connects[gap]+=0.5\n            if len(covering)==0:\n                gaps += 1\n    connects = [int(a) for a in connects]\n    print(max(connects)+gaps)\n\n    \n\n        \n"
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
