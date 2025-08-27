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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nx = int(input())\n# \ubb35 \ucc0c \ube60\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\nMAX = min(a[0], b[1])+min(a[1], b[2])+min(a[2], b[0])\nMIN = 0\ntmp = min(a[0], b[0]+b[2])\na[0] -= tmp\nttmp = min(a[1], b[0]+b[1])\na[1] -= ttmp\ntttmp = min(a[2], b[1]+b[2])\na[2] -= tttmp\nprint(sum(a), MAX)\n"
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
