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
        _SRC = "t = int(input())\n\nfor _ in range(t):\n\tn = int(input())\n\ta, b, c = map(int, input().split())\n\ts = input()\n\n\tt = [\"X\"] * n\n\twins = 0\n\tfor i, en in enumerate(s):\n\t\tif en==\"R\" and b:\n\t\t\tb-=1\n\t\t\tt[i] = \"P\"\n\t\t\twins += 1\n\t\telif en==\"P\" and c:\n\t\t\tc-=1\n\t\t\tt[i] = \"S\"\n\t\t\twins += 1\n\t\telif en==\"S\" and a:\n\t\t\ta-=1\n\t\t\tt[i] = \"R\"\n\t\t\twins += 1\n\n\tif wins < n/2:\n\t\tprint(\"NO\")\n\telse:\n\t\tprint(\"YES\")\n\t\tfor i, my in enumerate(t):\n\t\t\tif my==\"X\":\n\t\t\t\tif a:a-=1;t[i]=\"R\"\n\t\t\t\telif b:b-=1;t[i]=\"P\"\n\t\t\t\telif c:c-=1;t[i]=\"S\"\n\t\tprint(\"\".join(t))"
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
