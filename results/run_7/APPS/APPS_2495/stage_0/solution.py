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
        _SRC = "N = int(input())\nA = [int(_) for _ in input().split()]\n\ndef calc(A, y):\n    result = abs(A[0] - y)\n    t = y\n    if t == 0:\n        return 10**30\n    for a in A[1:N]:\n        tt = t + a\n        if t * tt >= 0:\n            m =  -t // abs(t)\n            result += abs(m - tt)\n            tt = m\n        t = tt\n    return result\n\nresult = min(calc(A, A[0]), calc(A, -1),  calc(A, +1))\n\nprint(result)\n"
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
