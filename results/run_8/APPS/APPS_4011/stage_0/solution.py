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
        _SRC = "def main():\n    n = int(input())\n    a = list(map(int, input()))\n    f = [0] + list(map(int, input().split()))\n    i = 0\n    while f[a[i]] <= a[i]:\n        i += 1\n        if i == n:\n            break\n    for j in range(i, n):\n        if f[a[j]] < a[j]:\n            break\n        else:\n            a[j] = f[a[j]]\n    print(\"\".join(str(x) for x in a))\n    return 0\n\nmain()"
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
