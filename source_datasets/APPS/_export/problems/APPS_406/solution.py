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
        _SRC = "n = int(input())\nl = list(map(int, input().split()))\nl.sort(key=lambda x: -x)\ni = 0\ncur = 0\nans = 0\nwhile i < len(l)-1:\n    if l[i] == l[i+1] or l[i]-1 == l[i+1]:\n        if cur == 0:\n            cur = l[i+1]\n        else:\n            ans += cur*l[i+1]\n            cur = 0\n        i += 2\n    else:\n        i += 1\nprint(ans)\n"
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
