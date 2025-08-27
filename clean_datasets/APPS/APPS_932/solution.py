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
        _SRC = "import sys\n\nm, n = map(int, input().split())\na = []\nfor _ in range(m):\n\ta.append(list(map(int, input().split())))\nb = [[1]*n for _ in range(m)]\nfor i in range(m):\n\tfor j in range(n):\n\t\tif(a[i][j] == 0):\n\t\t\tb[i] = [0]*n\n\t\t\tfor k in range(m):\n\t\t\t\tb[k][j] = 0\nfor i in range(m):\n\tfor j in range(n):\n\t\tif(a[i][j] == 1):\n\t\t\tgood = False\n\t\t\tif(1 in b[i]):\n\t\t\t\tgood = True\n\t\t\telse:\n\t\t\t\tfor k in range(m):\n\t\t\t\t\tif(b[k][j] == 1):\n\t\t\t\t\t\tgood = True\n\t\t\tif not good:\n\t\t\t\tprint('NO')\n\t\t\t\treturn\nprint(\"YES\")\nfor i in b:\n\tprint(' '.join([str(t) for t in i]))"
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
