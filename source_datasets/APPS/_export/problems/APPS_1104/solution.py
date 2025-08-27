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
        _SRC = "n = int(input())\n\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\n\ndef try_solve(t):\n    for i in range(n-1):\n        ok = False\n\n        for x in range(4):\n            if a[i] == t[i] | x and b[i] == t[i] & x:\n                t.append(x)\n                ok = True\n                break\n\n        if not ok:\n            return False\n\n    return True\n\nok = False\n\nfor x in range(4):\n    t = [x]\n\n    if try_solve(t):\n        print(\"YES\")\n        print(\" \".join(map(str, t)))\n        ok = True\n        break\n\nif not ok:\n    print(\"NO\")\n"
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
