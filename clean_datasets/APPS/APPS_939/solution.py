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
        _SRC = "import sys;\n\nnbDancers, nbDances = list(map(int, sys.stdin.readline().split(' ')));\ndancers = [0]*(nbDancers+1);\n\nfor line in sys.stdin:\n\ttaken = [False, False, False, False];\n\n\tds = list(map(int, line.split(' ')));\n\n\tfor d in ds:\n\t\ttaken[dancers[d]] = True;\n\n\tfor d in ds:\n\t\tif dancers[d] == 0:\n\t\t\tif not taken[1]:\n\t\t\t\tdancers[d] = 1;\n\t\t\t\ttaken[1] = True;\n\t\t\telif not taken[2]:\n\t\t\t\tdancers[d] = 2;\n\t\t\t\ttaken[2] = True;\n\t\t\telif not taken[3]:\n\t\t\t\tdancers[d] = 3;\n\t\t\t\ttaken[3] = True;\n\nprint((' '.join(map(str, dancers[1:]))));\n"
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
