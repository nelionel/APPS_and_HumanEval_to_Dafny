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
        _SRC = "#!/usr/bin/env python3\nimport itertools\n\nn = int(input())\n\n\ndata = [[] for i in range(5)]\n# print(data)\nfor i in range(n):\n    tmp = str(input())\n    if tmp[0] == \"M\":\n        data[0].append(tmp)\n    elif tmp[0] == \"A\":\n        data[1].append(tmp)\n    elif tmp[0] == \"R\":\n        data[2].append(tmp)\n    elif tmp[0] == \"C\":\n        data[3].append(tmp)\n    elif tmp[0] == \"H\":\n        data[4].append(tmp)\n\nans = 0\nfor i, j, k in itertools.combinations([0, 1, 2, 3, 4], 3):\n    ans += len(data[i])*len(data[j])*len(data[k])\nprint(ans)\n"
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
