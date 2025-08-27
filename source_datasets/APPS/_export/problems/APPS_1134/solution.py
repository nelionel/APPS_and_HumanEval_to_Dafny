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
        _SRC = "n = int(input())\nm = [int(i) for i in input().split()]\n\ndm = [0 for i in range(n)]\n\ndm[-1] = m[-1] + 1\n\nfor i in range(n - 2, -1, -1):\n    dm[i] = max(m[i] + 1, m[i+1], dm[i+1]-1)\n#print(dm)\nfor i in range(1, n):\n    dm[i] = max(dm[i], dm[i-1])\n#print(dm)\n\nprint(sum([dm[i] - 1 - m[i] for i in range(n)]))\n"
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
