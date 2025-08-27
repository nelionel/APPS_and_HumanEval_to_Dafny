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
        _SRC = "n,k = list(map(int,input().split()))\nif n > 2:\n\tif k == n:\n\t\tprint(\"-1\")\n\telif k < n-1:\n\t\tp = [n]\n\t\tfor i in range(2,k+2):\n\t\t\tp.append(i)\n\t\tp.append(1)\n\t\tfor i in range(k+2,n):\n\t\t\tp.append(i)\n\t\tprint(*p)\n\telif k == n-1:\n\t\tp = []\n\t\tfor i in range(1,n+1):\n\t\t\tp.append(i)\n\t\tprint(*p)\n\t\t\nelif n == 2:\n\tif k == 1:\n\t\tprint(\"1 2\")\n\telif k == 0:\n\t\tprint(\"2 1\")\n\telse:\n\t\tprint(\"-1\")\nelse:\n\tif k == 0:\n\t\tprint(\"1\")\n\telse:\n\t\tprint(\"-1\")\n"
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
