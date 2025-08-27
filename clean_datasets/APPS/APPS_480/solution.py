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
        _SRC = "#!/usr/bin/env python3\n\ndef main():\n    try:\n        while True:\n            s, x1, x2 = list(map(int, input().split()))\n            t1, t2 = list(map(int, input().split()))\n            p, d = list(map(int, input().split()))\n\n            def travel(src, trg):\n                nonlocal d\n                if src == trg:\n                    return 0\n                if src < trg:\n                    if d > 0:\n                        return trg - src\n                    else:\n                        d = 1\n                        return trg + src\n                else:\n                    if d < 0:\n                        return src - trg\n                    else:\n                        d = -1\n                        return s - src + s - trg\n\n            a = travel(p, x1)\n            b = travel(x1, x2)\n            print(\"%d\" % min(abs(x1 - x2) * t2, (a + b) * t1))\n\n    except EOFError:\n        pass\n\nmain()\n"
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
