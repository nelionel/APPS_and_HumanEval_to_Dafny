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
        _SRC = "from collections import namedtuple\nfrom operator    import itemgetter\n\nFriend = namedtuple(\"Friend\", \"m s\")\n\nn, d = list(map(int, input().split()))\nf = [ ]\nfor i in range(n):\n    f.append(Friend(*list(map(int, input().split()))))\nf.sort(key=itemgetter(0))\nleft = 0\ncur = f[0].s\nresult = cur\nfor i, fr in enumerate(f[1:], 1):\n    while left < i and f[left].m + d <= fr.m:\n        cur -= f[left].s\n        left += 1\n    cur += fr.s\n    result = max(result, cur)\nprint(result)\n"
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
