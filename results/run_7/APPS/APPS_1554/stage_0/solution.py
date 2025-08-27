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
        _SRC = "n = int(input())\ncnt = 0\ngems = list(map(int, input().split()))\npearls = set()\nfor i in range(n):\n    if gems[i] not in pearls:\n        pearls.add(gems[i])\n    else:\n        cnt += 1\n        pearls = set()\n    \nif cnt:\n    print(cnt)\n    first = 0\n    second = 0\n    pearls = set()\n    for i in range(n):\n        if gems[i] not in pearls:\n            pearls.add(gems[i])\n        else:\n            if second:\n                print(first + 1, second + 1)\n                first = second + 1\n            second = i\n            pearls = set()\n    print(first + 1, n)\nelse:\n    print('-1')"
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
