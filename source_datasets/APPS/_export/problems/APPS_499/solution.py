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
        _SRC = "def main():\n    n = int(input())\n    s = input()\n    \n    b, g, r = [s.count(i) for i in \"BGR\"]\n    \n    if min(b, g, r) > 0:\n        print(\"BGR\")\n        return\n    if max(b, g, r) == n:\n        if b == n: print(\"B\")\n        if g == n: print(\"G\")\n        if r == n: print(\"R\")\n        return\n    if max(b, g, r) == 1:\n        if b == 0: print(\"B\")\n        if g == 0: print(\"G\")\n        if r == 0: print(\"R\")\n        return\n    if max(b, g, r) == n - 1:\n        if b == n - 1: print(\"GR\")\n        if g == n - 1: print(\"BR\")\n        if r == n - 1: print(\"BG\")\n        return \n    \n    print(\"BGR\")\n    \n    \nmain()"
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
