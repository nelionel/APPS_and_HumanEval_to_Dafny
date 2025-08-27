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
        _SRC = "def main():\n    n = int(input())\n    a = list(sorted(set(map(int, input().split()))))\n    if len(a) > 3:\n        print(-1)\n    elif len(a) == 1:\n        print(0)\n    elif len(a) == 2:\n        d = a[1] - a[0]\n        if d & 1:\n            print(d)\n        else:\n            print(d >> 1)\n    else:\n        d = a[1] - a[0]\n        D = a[2] - a[1]\n        if d == D:\n            print(d)\n        else:\n            print(-1)\n    return 0\n\nmain()"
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
