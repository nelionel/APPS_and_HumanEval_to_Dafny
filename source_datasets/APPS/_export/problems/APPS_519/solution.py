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
        _SRC = "withFile = 0\n\nif(withFile == 1):\n    fin     = open('input.txt', 'r')\n    fout    = open('output.txt', 'w')\n\ndef getl():\n    if(withFile == 0):\n        return input()\n    else:\n        return fin.readline()\ndef printl(s):\n    if(withFile == 0):\n        print(s)\n    else:\n        fout.write(str(s))\ndef get_arr():\n    x = getl().split(' ')\n    if(x[-1] == ''):\n        x = x[:-1]\n    return list(map(int, x))\n\nl = get_arr()[0]\nb = get_arr()[0]\nc = get_arr()[0]\nt = l / (1.00 * b + c)\nprint(t*b)\n\n\nif(withFile == 1):\n    fin.close()\n    fout.close()"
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
