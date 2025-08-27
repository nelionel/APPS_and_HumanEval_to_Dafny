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
        _SRC = "import itertools\nimport re\nimport math\nimport getpass\nimport sys\n\ndebug = False\nfiles = False\nif getpass.getuser() == 'frohe':\n    debug = True\n\nif debug and files:\n    sys.stdin = open('test.in')\n\n\ndef ria():\n    return [int(i) for i in input().split()]\n\n\nn = ria()[0]\nar = ria()\nmp = {}\nfor i in ar:\n    mp[i] = 0\nfor n, i in enumerate(ar):\n    mp[i] = n\nmini = ar[0]\nfor i in mp:\n    if mp[mini]>mp[i]:\n        mini=i\nprint(mini)"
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
