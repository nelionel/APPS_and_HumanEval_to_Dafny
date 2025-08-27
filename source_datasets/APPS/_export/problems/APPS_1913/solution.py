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
        _SRC = "# import sys\n# sys.stdin = open('cf614b.in', 'r')\n\nimport re\n\np = re.compile(r'^10*$')\n\nn = int(input())\na = input().split()\n\nextra = '1'\nnumzero = 0\n\nfor ai in a:\n\tif ai == '0':\n\t\tprint(0)\n\t\treturn\n\telif p.match(ai):\n\t\tnumzero += len(ai) - 1\n\telse:\n\t\textra = ai\n\nprint(extra + '0' * numzero)"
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
