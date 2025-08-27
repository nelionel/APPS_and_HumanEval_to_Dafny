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
        _SRC = "n = int(input())\narr = []\nfor i in range(n):\n    s = input()\n    arr.append('<')\n    arr.append('3')\n    for j in range(len(s)):\n        arr.append(s[j])\narr.append('<')\narr.append('3')\ns = input()\ncur = 0\ni = 0\nwhile cur < len(s) and i < len(arr):\n    if s[cur] == arr[i]:\n        i+=1\n    cur+=1\nif i == len(arr):\n    print('yes')\nelse:\n    print('no')"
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
