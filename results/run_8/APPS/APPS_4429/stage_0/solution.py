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
        _SRC = "for testcase in range(int(input())):\n    vals = list(map(int, input().split()))\n    \n    ans = None\n    for a in vals:\n        for b in vals:\n            for c in vals:\n                if max(a, b) == vals[0] and max(a, c) == vals[1] and max(b, c) == vals[2]:\n                    ans = [a, b, c]\n    \n    if ans is None:\n        print(\"NO\")\n    else:\n        print(\"YES\")\n        print(*ans)\n                    \n"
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
