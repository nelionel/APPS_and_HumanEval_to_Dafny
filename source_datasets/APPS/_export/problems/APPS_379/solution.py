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
        _SRC = "#!/usr/bin/env python3\n\ndef main():\n    import re\n\n    n, m = list(map(int, input().split()))\n    left = right = -1\n    for i in range(n):\n        mt = re.search(r\"X+\", input())\n        if mt is not None:\n            t = mt.start()\n            if t != left != -1:\n                print(\"NO\")\n                break\n            left = t\n            t = mt.end()\n            if t != right != -1:\n                print(\"NO\")\n                break\n            right = t\n    else:\n        print(\"YES\")\n\nmain()\n"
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
