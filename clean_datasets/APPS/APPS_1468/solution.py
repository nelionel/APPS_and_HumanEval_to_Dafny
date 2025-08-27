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
        _SRC = "def sortHashtags(htags):\n\tdef shorten(j, i):\n\t\ts = 0\n\t\twhile s < len(htags[i]) and htags[i][s] == htags[j][s]:\n\t\t\ts += 1\n\t\thtags[j] = htags[j][:s]\n\n\tn = len(htags)\n\n\n\tfor i in range(n-1, 0, -1):\n\t\tif htags[i-1] > htags[i]:\n\t\t\tshorten(i-1, i)\n\n\treturn '\\n'.join(htags)\n\nn = int(input())\ntags = []\nfor i in range(n):\n\ttags.append(input())\n\nprint(sortHashtags(tags))\n"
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
