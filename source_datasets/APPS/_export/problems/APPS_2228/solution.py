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
        _SRC = "n = int(input())\n\nmp = {}\n\nfor _ in range(n):\n    a, b = map(int, input().split())\n    mp[a] = mp.get(a, 0) + 1\n    mp[b] = mp.get(b, 0) - 1\n\ncur = 0\nmaxi = 0\nmaxiy = 0\n\nfor i in sorted(mp):\n    cur += mp[i]\n\n    if cur > maxi:\n        maxi = cur\n        maxiy = i\n\nprint(maxiy, maxi)"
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
