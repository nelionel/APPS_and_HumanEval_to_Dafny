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
        _SRC = "def mini(arr, n, k): \n\tlo = [0 for i in range(n + 1)] \n\to = -1\n\t\n\tfor i in range(n): \n\t\tif (arr[i] == 1): \n\t\t\to = i \n\t\tlo[i] = o\n\ta= 0; i = 0\n\twhile(i < n): \n\t\tpos = lo[min(i + k - 1, n - 1)] \n\t\tif (pos == -1 or pos + k <= i): \n\t\t\treturn -1\n\t\ti = pos + k \n\t\ta+= 1\n\treturn a\nn,k=list(map(int,input().split()))\narr=[int(i) for i in input().split()]\nprint(mini(arr, n, k)) \n\n\n"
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
