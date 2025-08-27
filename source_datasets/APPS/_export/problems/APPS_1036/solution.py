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
        _SRC = "from typing import List\n\n\ndef winner(a: str, b: str) -> str:\n    return b if (a, b) in [(\"R\", \"P\"), (\"P\", \"S\"), (\"S\", \"R\")] else a\n\n\nN, K = list(map(int, input().split()))\nS: List[str] = list(input())\n\nfor i in range(K):\n    T: List[str] = S + S\n    S = [winner(T[2 * j], T[2 * j + 1]) for j in range(N)]\nprint((S[0]))\n"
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
