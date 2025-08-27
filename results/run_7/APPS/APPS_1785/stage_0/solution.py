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
        _SRC = "def main():\n    n = int(input())\n    l = [0] * 85\n    for c in input():\n        l[ord(c)] += 1\n    a, c, g, t = sorted(l[_] for _ in (65, 67, 71, 84))\n    if g < t:\n        print(1)\n    elif c < g:\n        print(pow(2, n, 1000000007))\n    elif a < c:\n        print(pow(3, n, 1000000007))\n    else:\n        print(pow(4, n, 1000000007))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
