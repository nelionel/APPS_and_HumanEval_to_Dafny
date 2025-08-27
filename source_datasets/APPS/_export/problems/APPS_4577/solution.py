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
        _SRC = "# 3 \u3064\u306e\u6574\u6570 A , B , C \u304c\u4e0e\u3048\u3089\u308c\u307e\u3059\u3002\n# \u6574\u6570 C \u304c A \u4ee5\u4e0a \u304b\u3064 B \u4ee5\u4e0b\u3067\u3042\u308b\u304b\u3092\u5224\u5b9a\u3057\u3066\u304f\u3060\u3055\u3044\u3002\n\nA,B,C = map(int,input().split())\n\nif C >= A and C <= B:\n    print('Yes')\n\nelse:\n    print('No')"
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
