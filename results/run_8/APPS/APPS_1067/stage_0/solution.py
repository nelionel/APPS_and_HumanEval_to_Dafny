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
        _SRC = "n = int(input())\nA = list(map(int, input().split()))\nm = 0\npos = 0\nneg = 0\nfor i in range(n):\n    if A[i] < 0:\n        neg += 1\n        m += (-A[i] - 1)\n        A[i] = -1\n    elif A[i] > 0:\n        pos += 1\n        m += (A[i] - 1)\n        A[i] = 1\nzer = n - pos - neg\nif zer:\n    print(m + zer)\nelif neg % 2 == 0:\n    print(m)\nelse:\n    print(m + 2)"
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
