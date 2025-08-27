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
        _SRC = "A,B,C,D=list(map(int,input().split()))\nfor i in range(2):\n    for j in range(2):\n        for k in range(2):\n            for l in range(2):\n                sum1 = 0\n                sum2 = 0\n                if i == 1:\n                    sum1 += A\n                else:\n                    sum2 += A\n                if j ==1:\n                    sum1 += B\n                else:\n                    sum2 += B\n                if k == 1:\n                    sum1 += C\n                else:\n                    sum2 += C\n                if l == 1:\n                    sum1 += D\n                else:\n                    sum2 += D\n                if sum1 == sum2:\n                    print(\"Yes\")\n                    return\nprint(\"No\")\n"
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
