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
        _SRC = "import copy\n\ndef process( s ):\n\tres = s[:]\n\tfor i in range( 1, len(s) ):\n\t\tif s[i] == 'G' and s[i - 1] == 'B':\n\t\t\tres[i], res[i - 1] = res[i - 1], res[i]\n\treturn res\n\nfl = input().split()\nn = int( fl[0] )\nt = int( fl[1] )\ns = input().split()[0]\nS = []\nfor i in range(n):\n\tS.append( s[i] )\nfor i in range(t):\n\tS = process( S )\nans = \"\"\nfor i in range(n):\n\tans += S[i]\nprint( ans )"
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
