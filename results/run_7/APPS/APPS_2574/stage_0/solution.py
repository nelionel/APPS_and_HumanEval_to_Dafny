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
        _SRC = "def read_line():\n    return list(map(int, input().split()))\ndef pr(l):\n    a = 1\n    for x in l:\n        a *= x\n    return a\n\nT = int(input())\nfor _ in range(T):\n    n = int(input())\n    l = list(sorted(read_line()))\n    l2 = list(reversed(l))\n    m = None\n    for i in range(6):\n        j = 5 - i\n        a = l[:i]\n        b = l2[:j]\n        p = pr(a) * pr(b)\n        if m == None or p > m:\n            m = p\n    print(m)\n\n\n"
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
