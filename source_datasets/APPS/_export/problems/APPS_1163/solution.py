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
        _SRC = "from itertools import *\n\ninStr=next(open('input.txt'))\nn=int(inStr.split()[0])\nm=int(inStr.split()[1])\n\n\nboys=repeat('B', n)\ngirls=repeat('G', m)\n\nif n>m:\n    pairs = zip_longest(boys, girls)\nelse:\n    pairs = zip_longest(girls, boys)\nresult = (y for x in pairs for y in x if y is not None)\nans = ''.join(result)\nopen('output.txt', 'w').write(ans)\nprint(ans)"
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
