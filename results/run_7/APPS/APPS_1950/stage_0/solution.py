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
        _SRC = "r = lambda: map(int, input().split())\n\nimport heapq\n\ndef main():\n\tn, = r()\n\ta = list(r())\n\tif len(a) % 2 == 0:\n\t\ta.append(0)\n\theapq.heapify(a)\n\tret = 0\n\twhile len(a) > 1:\n\t\tx = heapq.heappop(a)\n\t\ty = heapq.heappop(a)\n\t\tz = heapq.heappop(a)\n\t\tret += x + y + z\n\t\theapq.heappush(a, x + y + z)\n\tprint(ret)\n\nmain()"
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
