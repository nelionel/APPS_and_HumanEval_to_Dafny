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
        _SRC = "# \u3072\u3063\u304f\u308a\u304b\u3048\u3059\u306e\u304b\u3068\u304a\u4fdd\u3063\u305f\u3089180\u5ea6\u53cd\u8ee2\u3060\u3063\u305f\nn = int(input())\nd = []\nfor _ in range(n):\n    s = list(input())\n    d.append(s)\n\nd = sorted(d, key=lambda dd: len(dd), reverse=True)\nbase = {}\nfor c in d[0]:\n    if c not in base:\n        base[c] = 1\n    else:\n        base[c] += 1\n\nfor s in d[1:]:\n    tmp = {}\n    for c in s:\n        if c not in tmp:\n            tmp[c] = 1\n        else:\n            tmp[c] += 1\n    for k, v in base.items():\n        if k in tmp and base[k] >= 1:\n            base[k] = min(base[k], tmp[k])\n        else:\n            base[k] = -1\nans = []\nfor k, v in base.items():\n    if v > 0:\n        ans.append(k * v)\nans = sorted(ans)\nans = \"\".join(ans)\nprint(ans)"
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
