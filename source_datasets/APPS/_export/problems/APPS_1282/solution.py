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
        _SRC = "t = input()[:: -1]\ni = t.find('F')\nif i < 0: print(0)\nelse:\n    j = t.find('M', i + 1)\n    if j < 0: print(0)\n    else:\n        s, t = 0, t[j: t.rfind('M') + 1]\n        for k in t:\n            if k == 'M': s += 1\n            else: s = max(s - 1, 0)\n        print(s + t.count('F') + j - i - 1)"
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
