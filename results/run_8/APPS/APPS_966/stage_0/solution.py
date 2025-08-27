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
        _SRC = "def find(ins):\n\tins += 1\n\t\n\ttest = [int(i) for i in str(ins)]\n\t\n\tinlist = []\n\t\n\tfor i in test:\n\t\tif i in inlist:\n\t\t\t\n\t\t\ttest = find(ins)\n\t\t\tbreak\n\t\t\t\n\t\telse:\n\t\t\tinlist.append(i)\n\t\n\treturn ''.join(str(x) for x in test)\n\t\nins = int(input())\nprint(find(ins))"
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
