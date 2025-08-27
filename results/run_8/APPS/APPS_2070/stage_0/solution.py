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
        _SRC = "from collections import defaultdict\n\nl = list(map(int, input().split()))\nst = input()\ns = [(ord(i) - ord('a')) for i in st]\ntrack = [defaultdict(lambda: 0) for i in range(26)]\nres = 0\ns = [0] + s\npre = [0 for i in range(len(s))]\nfor i in range(1, len(s)):\n\tpre[i] = pre[i-1] + l[s[i]]\nfor i in range(1, len(s)):\n\tres += track[s[i]][pre[i-1]]\n\ttrack[s[i]][pre[i]] += 1\nprint(res)"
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
