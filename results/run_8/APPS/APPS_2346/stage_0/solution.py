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
        _SRC = "n = int(input())\nparent = [-1]*n\nisresp = [1]*n\nfor i in range(n):\n\tp, r = list(map(int, input().split()))\n\tp -= 1\n\tif r == 0:\n\t\tisresp[i] = 0\n\t\tif p>=0:\n\t\t\tisresp[p] = 0\nnore = []\nfor i in range(n):\n\tif isresp[i] == 1:\n\t\tnore.append(i+1)\nif not nore:\n\tprint(-1)\nelse:\n\tprint(\" \".join(map(str, nore)))\n"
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
