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
        _SRC = "def main():\n    n = int(input())\n    res = 0\n    la, lb = 0, 0\n    max_draw = -1\n    for _ in range(n):\n        a, b = [int(x) for x in input().split()]\n        mx = max(la, lb)\n        mn = min(a, b)\n        if mx <= max_draw:\n            mx = max_draw + 1\n        if mx <= mn:\n            res += mn - mx + 1\n            max_draw = mn\n        la, lb = a, b\n    print(res)\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
