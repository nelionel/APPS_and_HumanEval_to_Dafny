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
        _SRC = "import time\nimport random\n\nl = list(map(int, input().split()))\nassert len(l) == l[0] + 1\nl = l[1:]\nl.sort()\n\nv = [0 for i in range(10 ** 4)]\nfor i in range(4 * 10**5):\n    v[random.randrange(0, len(v))] = random.randrange(-1000, 1000)\n\nprint(' '.join(map(str, l)))\n"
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
