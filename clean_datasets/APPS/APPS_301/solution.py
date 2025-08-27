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
        _SRC = "u, v = list(map(int, input().split()))\nif v < u or (v - u) % 2 != 0:\n    print(-1)\nelse:\n    if u == v:\n        if u == 0:\n            print(0)\n        else:\n            print(\"1\\n\" + str(u))\n    else:\n        w = (v - u) // 2\n        if (w | u) == (w + u):\n            print(\"2\\n\" + str(w|u) + ' ' + str(w))\n        else:\n            print(\"3\\n\" + str(u) + ' ' + str(w) + ' ' + str(w))\n\n"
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
