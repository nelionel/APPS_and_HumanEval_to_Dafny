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
        _SRC = "\n# arr = [\n# 1, # 1\n# 0,\n# 0,\n# 1, # think so\n# 1, # not sure\n# 0, # not sure\n# 0, # 2\n# 1,\n# 1, # think so\n# 1,\n# 0,\n# 0,\n# 1,\n# 0,\n# 1,\n# 0,\n# ]\n\narr = [\n1, # 1\n0,\n0,\n1, # think so\n0, # not sure\n1, # not sure\n0, # 2\n1,\n1, # think so\n1,\n0,\n0,\n1,\n0,\n1,\n0,\n]\n\nn = int(input()) - 1\nprint(arr[n])\n\n# assert n in {1, 7} or n <= \n\n"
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
