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
        _SRC = "import sys\n\nn = int(sys.stdin.readline())\nl = [int(x) for x in sys.stdin.readline().split(' ')]\n\nind = sorted(list(range(len(l))), key=lambda x: l[x])\nh = l[ind[0]] - 1\nfor i in ind:\n    if l[i] <= h:\n        l[i] = h+1\n        h += 1\n    else:\n        h = l[i]\nprint(\" \".join([str(x) for x in l]))\n"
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
