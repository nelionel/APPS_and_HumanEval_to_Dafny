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
        _SRC = "n = int(input())\nA = input()\nx = A.count('G')\nnum_1 = 0\nnum_2 = 0\nmax_num = 0\nflag = 0\nfor i in range(n):\n    if A[i] == 'G' and flag == 0:\n        num_1 += 1\n    elif A[i] == 'G' and flag == 1:\n        num_2 += 1\n    elif A[i] == 'S' and flag == 0:\n        flag = 1\n    else:\n        if num_1 + num_2 + 1 <= x:\n            if num_1 + num_2 + 1 > max_num:\n                max_num = num_1 + num_2 + 1\n            num_1 = num_2\n            num_2 = 0\n            flag = 1\n        else:\n            if num_2 + num_1 > max_num:\n                max_num = num_1 + num_2\n            num_1 = num_2\n            num_2 = 0\n            flag = 1\nif num_1 + num_2 + 1 <= x:\n    if num_1 + num_2 + 1 > max_num:\n        max_num = num_1 + num_2 + 1\nelse:\n    if num_2 + num_1 > max_num:\n        max_num = num_1 + num_2\nprint(max_num)\n"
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
