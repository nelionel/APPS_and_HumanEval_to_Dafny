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
        _SRC = "3\n\nprev = dict()\n\ndef dfs(a, b):\n    if a > b:\n        return\n    if 2 * a not in prev:\n        prev[2 * a] = a\n        dfs(2 * a, b)\n    if 10 * a + 1 not in prev:\n        prev[10 * a + 1] = a\n        dfs(10 * a + 1, b)\n\n\n\na, b = list(map(int, input().split()))\ndfs(a, b)\n\nif b not in prev:\n    print(\"NO\")\nelse:\n    print(\"YES\")\n    path = []\n    while b != a:\n        path.append(b)\n        b = prev[b]\n    path.append(a)\n    path.reverse()\n    print(len(path))\n    print(*path)\n"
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
