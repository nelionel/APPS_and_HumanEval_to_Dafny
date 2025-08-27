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
        _SRC = "from collections import defaultdict\nmaxn = 2000000000\n\nmk = []\nbs = 1\n\nwhile bs <= maxn:\n    mk.append(bs)\n    bs *= 2\n\nn = int(input())\nls = [int(i) for i in input().split()]\n\ndic = defaultdict(int)\nfor i in ls:\n    dic[i] += 1\n\ncnt = 0\nfor i in ls:\n    dic[i] -= 1\n    flag = False\n    for j in mk:\n        if dic[j - i] > 0:\n            flag = True\n            break\n\n    if not flag:\n        cnt += 1\n    dic[i] += 1\n\nprint(cnt)\n"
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
