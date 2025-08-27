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
        _SRC = "import itertools\nimport bisect\n\nN = int(input())\nNums = [str(n) for n in range(1, N+1)]\n\np = int(''.join([n for n in input().split()]))\nq = int(''.join([n for n in input().split()]))\n\nper = itertools.permutations(Nums)\n\nnumlist = sorted([int(''.join(list(s))) for s in per])\n\na = bisect.bisect_left(numlist, p)\nb = bisect.bisect_left(numlist, q)\n\nprint(abs(a-b))"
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
