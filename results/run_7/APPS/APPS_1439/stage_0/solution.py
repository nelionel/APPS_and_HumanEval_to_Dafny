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
        _SRC = "__author__ = 'User'\nn, m = list(map(int, input().split()))\narr = list(map(int, input().split()))\nfor i in range(n):\n    arr[i] = arr[i] % m\nd = [0] * m\nfor e in arr:\n    t = [0] * m\n    t[e] = 1\n    for i in range(m):\n        if d[i] == 1:\n            #print(\"T\", i + e)\n            t[(i + e) % m] = 1\n    for i in range(m):\n        if t[i] == 1:\n            d[i] = 1\n    #print(d)\n    if d[0] == 1:\n        break\nif d[0] == 1:\n    print(\"YES\")\nelse:\n    print(\"NO\")\n#print(d)\n#print(arr)\n"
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
