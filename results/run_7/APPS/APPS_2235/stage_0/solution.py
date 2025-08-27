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
        _SRC = "import sys\nimport bisect\ninput = sys.stdin.readline\n\ntrips = int(input())\ndyn = [int(input()) for i in range(trips)]\n\ncmap = [0,20] + [0 for i in range(trips-1)]\n\nfor i in range(2,trips+1):\n    cmap[i] = min(cmap[i-1] + 20,\n                  cmap[bisect.bisect_left(dyn,dyn[i-1]-89)] + 50,\n                  cmap[bisect.bisect_left(dyn,dyn[i-1]-1439)] + 120)\n\nfor i in range(1,trips+1):\n    print(cmap[i]-cmap[i-1])\n\n"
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
