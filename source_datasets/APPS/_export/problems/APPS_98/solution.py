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
        _SRC = "a, b = [int(i) for i in input().split()]\nc, d = [int(i) for i in input().split()]\ne, f = [int(i) for i in input().split()]\nif c+e <=a and max(d,f) <=b:\n    print(\"YES\")\nelif c+e <=b and max(d,f) <=a:\n    print(\"YES\")\nelif c+f <=a and max(d,e) <=b:\n    print(\"YES\")\nelif c+f <=b and max(d,e) <=a:\n    print(\"YES\")\nelif d+e <=a and max(c,f) <=b:\n    print(\"YES\")\nelif d+e <=b and max(c,f) <=a:\n    print(\"YES\")\nelif d+f <=a and max(c,e) <=b:\n    print(\"YES\")\nelif d+f <=b and max(c,e) <=a:\n    print(\"YES\")\nelse:\n    print(\"NO\")\n"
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
