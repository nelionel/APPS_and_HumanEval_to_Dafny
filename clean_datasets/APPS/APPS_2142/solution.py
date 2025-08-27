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
        _SRC = "for  testcases in range(int(input())):\n\tn,m = list(map(int,input().split()))\n\tar = list(map(int,input().split()))\n\tbr = list(map(int, input().split()))\n\tflag = 0 \n\tans = 0\n\tfor i in ar:\n\t\tfor j in br:\n\t\t\tif i == j :\n\t\t\t\tans = i \n\t\t\t\tflag = 1\n\t\t\t\tbreak\n\tif flag == 0 :\n\t\tprint(\"NO\")\n\telse:\n\t\tprint(\"YES\")\n\t\tprint(1,ans)\t\t\t\t\n"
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
