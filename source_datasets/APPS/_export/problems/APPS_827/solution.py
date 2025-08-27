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
        _SRC = "n = int(input())\nt = input()\nif n == 1:\n    if t == \"0\":\n        print((10 ** 10))\n    else:\n        print((2 * 10 ** 10))\nelif n == 2:\n    if t == \"00\":\n        print((0))\n    elif t == \"01\":\n        print((10 ** 10 - 1))\n    elif t == \"10\":\n        print((10 ** 10))\n    else:  # 11\n        print((10 ** 10))\nelse:\n    repeat_num = (n + 6) // 3\n    ref = \"110\" * repeat_num\n    num_in_ref = 0\n    flag_over = 0  #\n    if ref[:n] == t:\n        num_in_ref += 1\n        if n % 3 == 0:\n            flag_over = 1\n    elif ref[1 : n + 1] == t:\n        num_in_ref += 1\n    elif ref[2 : n + 2] == t:\n        num_in_ref += 1\n        if n % 3 == 2:\n            flag_over = -1\n    # print(ref[: n + 1], t)\n    print((num_in_ref * (10 ** 10 - repeat_num + 2) + flag_over))\n\n"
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
