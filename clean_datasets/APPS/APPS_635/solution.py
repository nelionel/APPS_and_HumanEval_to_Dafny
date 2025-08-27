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
        _SRC = "# map(int, input().split())\n# list(map(int, input().split()))\nn, m = list(map(int, input().split()))\nm -= 1\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\nif a[0] == 0:\n    print(\"NO\")\n    return\nelif a[m] == 1:\n    print(\"YES\")\n    return\nelif b[m] == 0:\n    print(\"NO\")\n    return\nelse:\n    for i in range(m, n):\n        if a[i] and b[i]:\n            print(\"YES\")\n            return\n    print(\"NO\")\n"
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
