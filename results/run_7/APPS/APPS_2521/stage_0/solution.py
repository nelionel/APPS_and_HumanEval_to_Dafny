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
        _SRC = "import heapq\n\ndata = int(input())\narray = [int(_) for _ in input().split()]\n\nX = array[0:data]\nB = array[data:2*data]\nY = [-_ for _ in array[2*data:3*data]]\n\nheapq.heapify(X)\nheapq.heapify(Y)\n\nx = [sum(X)]\ny = [sum(Y)]\n\nfor i in range(data):\n    x += [B[i] - heapq.heappushpop(X, B[i])]\n    y += [-B[-1-i] - heapq.heappushpop(Y, -B[-1-i])]\n\nfor i in range(data):\n    x[i+1] = x[i]+x[i+1]\n    y[i+1] = y[i]+y[i+1]\n\nprint(max([x[_] + y[-1 - _] for _ in range(data+1)]))"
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
