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
        _SRC = "n, x = list(map(int, input().split()))\nar = list(map(int, input().split()))\n\ncnt = {}\nans = 0\nfor val in ar:\n\tcur = val ^ x\n\t\n\tif cur in cnt:\n\t\tans += cnt[cur]\n\t\n\tif val in cnt:\n\t\tcnt[val] += 1\n\telse:\n\t\tcnt[val] = 1\n\nprint(ans)\n\n"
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
