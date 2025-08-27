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
        _SRC = "n = int(input())\n#n = 2*n\nx = list(map(int, input().split()))\n\nx.sort()\n\nmn = 10**10\nfor a in range(2*n):\n\tfor b in range(a+1, 2*n):\n\t\t# exclude a, b\n\t\tp = x[:a] + x[a+1:b] + x[b+1:]\n\t\t#print(a, b, p)\n\t\tsm = 0\n\t\tfor i in range(n-1):\n\t\t\tsm += p[2*i+1] - p[2*i]\n\t\tmn = min(mn, sm)\n\nprint(mn)\n"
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
