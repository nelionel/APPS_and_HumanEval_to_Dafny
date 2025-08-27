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
        _SRC = "n, q = list(map(int, input().split()))\nservers = [0] * n\nfor _ in range(q):\n    t, k, d = list(map(int, input().split()))\n    # free = [i for i, x in enumerate(servers) if x < t]\n    free = []\n    for sn in range(n):\n        if servers[sn] < t:\n            free.append(sn)\n        if len(free) == k:\n            break\n    if len(free) < k:\n        print(-1)\n\n    else:\n\n        for sn in free:\n            servers[sn] = t + d - 1\n\n        print(sum([x + 1 for x in free]))\n"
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
