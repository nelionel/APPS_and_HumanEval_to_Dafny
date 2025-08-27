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
        _SRC = "n = int( input().split()[0] )\nanswer = 0\nh = []\na = []\nfor i in range( 0, n ):\n\tteam = input().split()\n\th.append( int( team[0] ) )\n\ta.append( int( team[1] ) )\nfor i in range( 0, n ):\n\tfor j in range( 0, n ):\n\t\tif i == j:\n\t\t\tcontinue\n\t\tif h[i] == a[j]:\n\t\t\tanswer += 1\nprint( answer )\n"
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
