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
        _SRC = "\ndef modify(string, index):\n    \n    if string[index] == '0':\n        key = 0\n    else:\n        key = 10 - int(string[index])\n    bad = ''\n    for i in string:\n        bad += str((int(i) + key) % 10)\n    return bad[index:] + bad[:index]\n\n\nx = int(input())\ny = input()\nminx = 'zzzzzzzzz'\nfor i in range(x):\n    minx = min(minx, modify(y, i))\nprint(minx)\n"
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
