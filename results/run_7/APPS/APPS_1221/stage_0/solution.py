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
        _SRC = "def main():\n    n, m = [int(x) for x in input().split()]\n    a = sorted([int(x) for x in input().split()])\n    b = sorted([int(x) for x in input().split()])\n    \n    vv = max(a[0] * b[0], a[-1]* b[0], a[0]*b[-1],a[-1]*b[-1])\n    if vv == a[0] * b[0] or vv == a[0]*b[-1]:\n        a.pop(0)\n    else:\n        a.pop(-1)\n        \n    vv = max(a[0] * b[0], a[-1]* b[0], a[0]*b[-1],a[-1]*b[-1])\n    \n    print(vv)\n    \ndef __starting_point():\n    main()\n\n__starting_point()"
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
