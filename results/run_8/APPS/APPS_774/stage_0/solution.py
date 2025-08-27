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
        _SRC = "import sys\n\ns = input()\nall = s.split()\n\nans = \"lol\"\nn = int(all[2])\nx = float(all[0])\ny = float(all[1])\n\na = 0\nb = 1\ndif = x / y\nfor i in range(1, n + 1):\n    #print(str(a) + \" : \" + str(b) + \" : \" + str(dif))\n    na = int((x * i) / y)\n    if (dif > (abs(x * i - na * y) / (y * i))):\n        a = na\n        b = i\n        dif = abs(x * i - na * y) / (y * i)\n    na = na + 1\n    if (dif > (abs(x * i - na * y) / (y * i))):\n        a = na\n        b = i\n        dif = abs(x * i - na * y) / (y * i)\n    #print(str(a) + \" : \" + str(b) + \" : \" + str(dif))\nans = str(a) + \"/\" + str(b)\n    #print (a / b)\nprint(ans)\n    \n"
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
