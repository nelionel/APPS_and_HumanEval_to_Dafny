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
        _SRC = "def main():\n    s, x, pfx = input(), 0, []\n    a, b = list(map(int, input().split()))\n    try:\n        for i, c in enumerate(s, 1):\n            x = (x * 10 + ord(c) - 48) % a\n            if not x and s[i] != '0':\n                pfx.append(i)\n    except IndexError:\n        pass\n    x, p, i = 0, 1, len(s)\n    for stop in reversed(pfx):\n        for i in range(i - 1, stop - 1, -1):\n            x = (x + (ord(s[i]) - 48) * p) % b\n            p = p * 10 % b\n        if not x:\n            print(\"YES\")\n            print(s[:i])\n            print(s[i:])\n            return\n    print(\"NO\")\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
