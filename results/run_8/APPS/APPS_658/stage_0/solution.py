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
        _SRC = "\nn, w, v, u = list(map(int, input().split()))\nversh = []\nfor i in range(n):\n    a, b = list(map(int, input().split()))\n    versh.append((a, b))\nversh.sort(key=lambda x : x[1])\nfor i in versh:\n    if i[0] / v < i[1] / u:\n        break\nelse:\n    print(w / u)\n    return\ny = 0\ntime = 0\nfor i in versh:\n    x = i[0] - time * v\n    if x < 0:\n        continue\n    if x / v >= (i[1] - y) / u:\n        time += x / v\n        y = i[1]\ntime += (w - y) / u\nprint(time)\n"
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
