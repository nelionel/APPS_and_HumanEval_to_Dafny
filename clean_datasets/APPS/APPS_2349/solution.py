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
        _SRC = "tst = int(input())\nfor i in range(0, tst):\n    n = int(input())\n    ans = 1\n    l = 1\n    p = []\n    while l <= n:\n        ans += 1\n        l = n // (n // l)\n        p.append(n // l)\n        l += 1\n    p.append(0)\n    p.reverse()\n    print(len(p))\n    print(\" \".join(str(x) for x in p))"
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
