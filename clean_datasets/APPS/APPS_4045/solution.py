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
        _SRC = "n = int(input())\ns = input()\nt = input()\n#n = 1\n#s2 = [\"aa\", \"ab\", \"ac\", \"ba\", \"bb\", \"bc\", \"ca\", \"cb\", \"cc\"]\nus = [\"abc\", \"acb\", \"bac\", \"bca\", \"cab\", \"cba\"]\nflag = 0\nfor u in us:\n    if (s in u or t in u):\n        continue\n    if (n > 1 and (s in (u[2] + u[0]) or t in (u[2] + u[0]))):\n        continue\n    flag = 1\n    print(\"YES\")\n    print(u * n)\n    return\n\nif (not flag):\n    for u in us:\n        if (s in u or t in u):\n            continue\n        print(\"YES\")\n        print(u[0] * n + u[1] * n + u[2] * n)\n        return"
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
