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
        _SRC = "t = int(input())\nwhile t:\n    arr = list(map(int, input().split()))\n    c = 0\n    for i in arr:\n        if i % 2 == 1:\n            c += 1\n    if c <= 1:\n        print(\"Yes\")\n    else:\n        if arr[0] and arr[1] and arr[2]:\n            arr[3] += 3\n            arr[0] -= 1\n            arr[1] -= 1\n            arr[2] -= 1\n            c = 0\n            for i in arr:\n                if i % 2 == 1:\n                    c += 1\n            if c <= 1:\n                print(\"Yes\")\n            else:\n                print(\"No\")\n        else:\n            print(\"No\")\n    t -= 1"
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
