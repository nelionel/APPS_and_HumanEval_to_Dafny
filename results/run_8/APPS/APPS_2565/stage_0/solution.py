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
        _SRC = "for _ in range(int(input())):\n    a,b,c = list(map(int, input().split()))\n    x,y,z = list(map(int, input().split()))\n\n    temp = min(c,y)\n    ans = 2*temp\n    c -= temp\n    y -= temp\n    temp = min(c,z)\n    c -= temp\n    z -= temp\n    temp = min(c,x)\n    c -= temp\n    x -= temp\n\n    temp = min(a,z)\n    a -= temp\n    z -= temp\n    temp = min(b,z)\n    ans -= 2*temp\n    b -= temp\n    z -= temp\n    print(ans)\n"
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
