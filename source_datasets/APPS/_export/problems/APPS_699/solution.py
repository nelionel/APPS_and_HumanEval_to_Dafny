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
        _SRC = "import sys\nf = sys.stdin\n# f = open(\"input.txt\", \"r\")\ny, k, n = map(int, f.readline().strip().split())\n\nif y >= n:\n    first = -1\nelse:\n    t = k\n    while t <= y:\n        t += k\n    first = t-y\nif first == -1:\n    print(-1)\nelse:\n    if first+y > n:\n        print(-1)\n    else:\n        res = []\n        for i in range(first, n+1-y, k):\n            res.append(i)\n        print(*res)"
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
