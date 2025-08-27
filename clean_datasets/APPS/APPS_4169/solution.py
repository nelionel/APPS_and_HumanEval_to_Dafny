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
        _SRC = "N,M=map(int, input().split())\nAB=sorted([list(map(int, input().split())) for _ in range(N)])\n\ncnt=0\ngokei=0\nfor ab in AB:\n\tif M-cnt>ab[1]:\n\t\tgokei+=ab[1]*ab[0]\n\t\tcnt+=ab[1]\n\telse:\n\t\tgokei+=(M-cnt)*ab[0]\n\t\tcnt+=M-cnt\n\t\n\tif cnt==M:\n\t\tprint(gokei)\n\t\treturn"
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
