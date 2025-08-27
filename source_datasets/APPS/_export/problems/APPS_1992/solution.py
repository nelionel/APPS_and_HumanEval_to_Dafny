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
        _SRC = "n, m, k = map(int, input().split())\narr = [0] * n\npl = [0] * n\nz = 0\nfor i in input().split():\n    j = int(i)\n    arr[j - 1] = z\n    pl[z] = j - 1\n    z += 1\n#print(arr, pl)\nr = 0\nfor i in input().split():\n    j = int(i) - 1\n    c = arr[j]\n    r += c // k + 1\n    if c != 0:\n        pl[c - 1], pl[c] = pl[c], pl[c - 1]\n        arr[pl[c]] += 1\n        arr[j] -= 1\n    #print(arr, pl)\nprint(r)"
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
