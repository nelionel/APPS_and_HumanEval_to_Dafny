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
        _SRC = "#!/usr/bin/env python3\n\ntry:\n    while True:\n        n = int(input())\n        prev_x, prev_y = list(map(int, input().split()))\n        prev_d = 0\n        result = 0\n        for i in range(n):\n            x, y = list(map(int, input().split()))\n            if y > prev_y:\n                d = 0\n            elif x > prev_x:\n                d = 1\n            elif y < prev_y:\n                d = 2\n            else:\n                d = 3\n            if ((d + 1) & 0x3) == prev_d:\n                result += 1\n            prev_x, prev_y = x, y\n            prev_d = d\n        print(result)\n\nexcept EOFError:\n    pass\n"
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
