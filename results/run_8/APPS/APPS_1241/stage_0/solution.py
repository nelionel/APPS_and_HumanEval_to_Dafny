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
        _SRC = "#!/usr/bin/env python3\n\ntry:\n    while True:\n        n, k = map(int, input().split())\n        a = list(map(int, input().split()))\n        left = 0\n        result = -1\n        cur = 0\n        for i in range(n):\n            if not a[i]:\n                if k:\n                    k -= 1\n                else:\n                    if i - left > result:\n                        res_left = left\n                        res_right = i\n                        result = i - left\n                    while left < i and a[left]:\n                        left += 1\n                    left += 1\n\n        if i + 1 - left > result:\n            res_left = left\n            res_right = i + 1\n            result = i + 1 - left\n\n        print(result)\n        for i in range(res_left):\n            print(a[i], end=' ')\n        for i in range(result):\n            print(end=\"1 \")\n        for i in range(res_right, n):\n            print(a[i], end=' ')\n        print()\n\nexcept EOFError:\n    pass\n"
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
