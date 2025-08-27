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
        _SRC = "n, t = list(map(int, input().split()))\na = [int(x) for x in input().split()]\n\notv = 0\n\ndef rec(t, a):\n\tnonlocal otv\n\ts = 0\n\tfor c in a:\n\t\ts += c\n\tkol = t // s\n\tkol = max(kol, 0)\n\totv += (kol * len(a))\n\toctat = t - kol * s\n\tres = []\n\tsu = 0\n\tfor c in a:\n\t\tif su + c <= octat:\n\t\t\tres.append(c)\n\t\t\tsu += c\n\tif su == 0:\n\t\tprint(otv)\n\t\treturn\n\t#print(octat, res, otv)\n\trec(octat, res)\n\nrec(t, a)\n"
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
