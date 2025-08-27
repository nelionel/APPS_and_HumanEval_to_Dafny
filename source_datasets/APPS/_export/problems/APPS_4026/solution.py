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
        _SRC = "def is_symmetric(a):\n\treturn a[0][1]==a[1][0]\nfor _ in range(int(input())):\n\tdef two_ints():\n\t\treturn list(map(int,input().split()))\n\tn, m = map(int,input().split())\n\ttiles = [[two_ints(),two_ints()] for i in range(n)]\n\tprint(\"YES\" if m%2==0 and any([is_symmetric(tile) for tile in tiles]) else \"NO\")"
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
