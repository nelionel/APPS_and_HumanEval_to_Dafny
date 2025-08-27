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
        _SRC = "# tested by Hightail - https://github.com/dj3500/hightail\n\n\nfrom heapq import heappop, heappush\nfrom sys import stdin, stdout\n\n\nread, read_array = stdin.readline, lambda: stdin.readline().split()\nwrite = lambda *args, **kw: stdout.write(kw.get('sep', ' ').join(str(a) for a in args) + kw.get('end', '\\n'))\nwrite_array = lambda arr, **kw: stdout.write(kw.get('sep', ' ').join(str(a) for a in arr) + kw.get('end', '\\n'))\nread_int, read_int_array = lambda: int(read()), lambda: [int(p) for p in read_array()]\nread_float, read_float_array = lambda: float(read()), lambda: [float(p) for p in read_array()]\n\n\nn, k = read_int_array()\nheap = []\nbusy = 0\ntime = 0\nfinish = [0] * n\nfor i in range(n):\n    if busy == k:\n        time = heappop(heap)\n        busy -= 1\n    else:\n        time = 0\n    start, minutes = read_int_array()\n    if start > time:\n        time = start\n    heappush(heap, time + minutes)\n    finish[i] = time + minutes\n    busy += 1\n\nwrite_array(finish, sep='\\n')"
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
