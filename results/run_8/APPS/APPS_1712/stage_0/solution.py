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
        _SRC = "__author__ = 'PrimuS'\nn, a, b = (int(x) for x in input().split())\nmobs = [0] * n\nfor i in range(n):\n    mobs[i] = int(input())\n\ntotal = a + b\nans = [0] * (total + 1)\naa = 0\nbb = 0\n\nans[0] = 2\ni = 1\nwhile i <= total:\n    t1 = aa + b\n    t2 = bb + a\n    if t1 == t2:\n        aa += b\n        bb += a\n        ans[i] = 2\n        ans[i + 1] = 2\n        i += 2\n    elif t1 < t2:\n        aa = t1\n        ans[i] = 0\n        i += 1\n    else:\n        bb = t2\n        ans[i] = 1\n        i += 1\n\nres = [\"\"] * len(mobs)\ni = 0\nfor m in mobs:\n    k = m % total\n    if ans[k] == 0:\n        res[i] = \"Vanya\"\n    elif ans[k] == 1:\n        res[i] = \"Vova\"\n    else:\n        res[i] = \"Both\"\n    i += 1\n\nprint(\"\\n\".join(res))"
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
