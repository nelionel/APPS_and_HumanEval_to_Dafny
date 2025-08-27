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
        _SRC = "n = int(input())\np = list(map(int, input().split()))\n\nls = []\nvisited = [False for _ in range(n)]\ncnt = 0\nfor i in range(n):\n    j = i\n    cnt = 0\n    while not visited[j]:\n        visited[j] = True\n        cnt += 1\n        j = p[j] - 1\n    if 0 < cnt:\n        ls.append(cnt)\n\nls.sort()\nif 1 < len(ls):\n    ls[-2] += ls[-1]\n    ls.pop()\n\nprint(sum([x**2 for x in ls]))\n\n"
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
