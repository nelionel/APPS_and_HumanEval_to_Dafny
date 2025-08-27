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
        _SRC = "n, m = map(int, input().split())\n\np = ''\nq = []\n\narr = [input() for __ in range(n)]\ns = set(arr)\nfor z in arr:\n    if z == z[::-1]:\n        p = z\n    else:\n        if z not in s: continue\n        if z[::-1] in s:\n            s.remove(z)\n            s.remove(z[::-1])\n            q += z,\n\nres = ''.join(q)\nres = res + p + res[::-1]\nprint(len(res))\nprint(res)"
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
