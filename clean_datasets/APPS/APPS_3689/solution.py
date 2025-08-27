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
        _SRC = "import sys\nreader = (s.rstrip() for s in sys.stdin)\ninput = reader.__next__\n\nn,k = list(map(int, input().split()))\na = list(map(int, input()))\nb = a[:k]\nc = [b[i%k] for i in range(n)]\nif tuple(a)>tuple(c):\n    d = int(\"\".join(map(str, b)))\n    d += 1\n    b = list(map(int, str(d)))\n    c = [b[i%k] for i in range(n)]\nprint(len(c))\nprint(\"\".join(map(str, c)))\n\n"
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
