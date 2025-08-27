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
        _SRC = "import sys\n\nfin = sys.stdin\nfout = sys.stdout\n\n#fin = open(\"input.txt\", 'r')\n#fout = open(\"output.txt\", 'w')\n\ns = fin.readline().strip()\nn = len(s)\nfor L in range(n):\n    for R in range(L + 1, n + 1):\n        s1 = s[:L]\n        s2 = s[L:R]\n        s3 = s[R:]\n        if (s1 + s3 == \"CODEFORCES\"):\n            print(\"YES\")\n            return\nprint(\"NO\")\n"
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
