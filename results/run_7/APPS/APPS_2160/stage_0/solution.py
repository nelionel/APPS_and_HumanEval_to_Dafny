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
        _SRC = "nCells, nQueries = list(map(int, input().split()))\nqueries = list(map(int, input().split()))\nseen = [False] * 100002\nbad = set()\nfor q in queries:\n    if not seen[q]:\n        seen[q] = True\n        bad.add((q, q))\n    if seen[q - 1]:\n        bad.add((q - 1, q))\n    if seen[q + 1]:\n        bad.add((q + 1, q))\nprint((nCells - 1) * 2 + nCells - len(bad))\n"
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
