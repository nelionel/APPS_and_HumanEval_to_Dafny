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
        _SRC = "import sys\nmy_file = sys.stdin\n##my_file = open(\"input.txt\", \"r\")\nnum = int(my_file.readline().strip(\"\\n\"))\nangles = my_file.read().split()\nangles = [int(i) for i in angles]\nfor i in angles:\n    if 360%(180-i)>0:\n        print(\"NO\")\n    else:\n        print(\"YES\")"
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
