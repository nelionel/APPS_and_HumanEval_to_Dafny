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
        _SRC = "def main():\n    from collections import deque\n    \n    n, m = [int(i) for i in input().split()]\n    children = deque([0, int(v), i + 1] for i, v in enumerate(input().split()))\n    \n    while len(children) > 1:\n        tmp = children.popleft()\n        tmp[0] += m\n        if tmp[1] > tmp[0]:\n            children.append(tmp)\n    \n    print(children.popleft()[2])\n\n\nmain()\n"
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
