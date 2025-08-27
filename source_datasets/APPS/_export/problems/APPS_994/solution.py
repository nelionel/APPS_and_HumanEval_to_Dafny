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
        _SRC = "3\n\nimport sys\n\n(n, m) = list(map(int, input().split()))\n\nfirstData = None \n\nmaxHeight = -1\n\nfor i in range(m):\n    (d, h) = list(map(int, input().split()))\n\n    if firstData is None:\n        firstData = (d, h)\n    else:\n        if (d - prevD) < abs(h - prevH):\n            print (\"IMPOSSIBLE\")\n            return\n        maxH = max(h, prevH)\n        minH = min(h, prevH)\n        resource = d - prevD - (maxH - minH) # \"free\" days for going up-down\n        possibleH = maxH + resource // 2\n        maxHeight = max(maxHeight, possibleH)\n\n    (prevD, prevH) = (d, h)\n    lastData = (d, h)\n\nmaxHeight = max(maxHeight, firstData[1] + firstData[0] - 1)\nmaxHeight = max(maxHeight, lastData[1] + (n - lastData[0]))\n\nprint (maxHeight)\n"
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
