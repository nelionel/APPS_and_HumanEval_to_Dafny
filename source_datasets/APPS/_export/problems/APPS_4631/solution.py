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
        _SRC = "from queue import deque\n\nn, m = map(int, input().split())\narr = list(map(int, input().split()))\narr.sort()\n\nused = set(arr)\nq = deque()\nfor i in range(n):\n    q.append([arr[i] - 1, 1, -1])\n    q.append([arr[i] + 1, 1, 1])\n\nret = []\ns = 0\nwhile m:\n    x, l, dr = q.popleft()\n    a = x + dr\n    if not a in used:\n        q.append([a, l + 1, dr])\n    if not x in used:\n        used.add(x)\n        ret.append(x)\n        m -= 1\n        s += l\nprint(s)\nprint(*ret)"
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
