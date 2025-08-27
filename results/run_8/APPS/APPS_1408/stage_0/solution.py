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
        _SRC = "3\n\nn = int(input())\nbooks = [[], []]\nfor _ in range(n):\n    t, w = tuple(map(int, input().split()))\n    books[t - 1].append(w)\nfor _ in range(2):\n    books[_].sort()\n#print(books)\nans = 10**9\nfor i in range(len(books[0]) + 1):\n    for j in range(len(books[1]) + 1):\n        hor = sum(books[0][:i]) + sum(books[1][:j])\n        ver = len(books[0]) - i + 2 * (len(books[1]) - j)\n        if hor <= ver and ver < ans:\n            ans = ver\n        #print(i, j, hor, ver, ans)\nprint(ans)\n"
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
