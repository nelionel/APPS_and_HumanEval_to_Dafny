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
        _SRC = "v1, v2, v3, vm = [int(k) for k in input().split(' ') if k]\nminA = max(v3, vm)\nmaxA = 2 * min(v3, vm)\nif maxA < minA:\n    print(-1)\nelse:\n    a = minA\n    minB = max(v2, a + 1, 2 * vm + 1)\n    maxB = 2 * v2\n    if maxB < minB:\n        print(-1)\n        return\n    b = minB\n    minC = max(v1, b + 1, 2 * vm + 1)\n    maxC = 2 * v1\n    if maxC < minC:\n        print(-1)\n        return\n    c = minC\n    print(c)\n    print(b)\n    print(a)\n    \n"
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
