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
        _SRC = "x = list(map(float, input(\" \").split()))\r\namount=int(x[0])\r\nbal=float(x[1])\r\nif amount+0.5 > bal or amount % 5 != 0:\r\n    print(\"{:.2f}\".format(bal))\r\nelse:\r\n    bal = bal - amount-0.5\r\n    print(\"{:.2f}\".format(bal))\r\n\r\n"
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
