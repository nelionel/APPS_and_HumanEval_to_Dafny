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
        _SRC = "import sys\n\nin1 = sys.stdin.readlines()\nN = int(in1[0])\n#N = 10 ** 18\n#N = 2\n\"\"\"\n0 + 0 = 0\n0 x 0 = 0\n\n1 + 0 = 1\n1 x 0 = 1\n\n2 + 0 = 2\n2 x 0 = 2\n1 + 1 = 2\n1 x 1 = 0\n\n3 + 0 = 3\n3 x 0 = 3\n2 + 1 = 3\n2 x 1 = 3\n\"\"\"\np = 10 ** 9 + 7\n\ndef f(n):\n    if n in d:\n        return d[n]\n    d[n] = f(n // 2) + f((n - 1) // 2) + f((n - 2) // 2)\n    return d[n]\n\nd = {0: 1, 1: 2}\nprint((f(N) % p))\n"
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
