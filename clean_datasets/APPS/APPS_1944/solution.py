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
        _SRC = "n = int(input())\narr = []\nfor i in range(n):\n\ta,b = map(int, input().split(' '))\n\tarr.append((a,b))\narr = sorted(arr)\nfor i in range(n-1):\n\tif(arr[i][1]>arr[i+1][1]):\n\t\tprint(\"Happy Alex\")\n\t\tbreak\nelse:\n\tprint(\"Poor Alex\")"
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
