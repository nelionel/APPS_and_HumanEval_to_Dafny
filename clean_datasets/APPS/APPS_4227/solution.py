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
        _SRC = "from collections import defaultdict\nN, M = list(map(int, input().split()))\n\nd = defaultdict(list)\nfor _ in range(M):\n    a, b = list(map(int, input().split()))\n    d[a].append(b)\n    d[b].append(a)\n\n\ndef dfs(n, path):\n    count = 0\n    path.append(n)\n    if len(path) == N:\n        count += 1\n        return count\n    for i in d[n]:\n        if i not in path:\n            count += dfs(i, path)\n            path.pop()\n\n    return count\n\n\nprint((dfs(1, [])))\n"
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
