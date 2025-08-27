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
        _SRC = "import sys\nf = sys.stdin\n#f = open(\"input.txt\", \"r\")\na = [list(map(int, i.split())) for i in f.read().strip().split(\"\\n\")]\ndef solve():\n    s = a[0][2] + a[2][0]\n    for i in range(1, s):\n        a[0][0] = i\n        a[2][2] = s-i\n        if sum(a[0]) == sum(a[2]):\n            break\n    a[1][1] = sum(a[0]) - sum(a[1])\n    for i in a:\n        print(*i)\nsolve()"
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
