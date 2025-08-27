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
        _SRC = "K = int(input())\n\na = [7] * (K + 1)\na[0] %= K\nfor i in range(1, K+1):\n    a[i] = (10*a[i-1] + 7) % K\n\nans = [i+1 for i, ai in enumerate(a) if ai == 0]\n\nif len(ans) > 0:\n    print((ans[0]))\nelse:\n    print((-1))\n"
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
