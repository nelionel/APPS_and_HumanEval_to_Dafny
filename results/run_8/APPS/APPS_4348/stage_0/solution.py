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
        _SRC = "from collections import Counter, defaultdict\nfrom string import ascii_lowercase as al\n\nn, k = list(map(int, input().split()))\ns = list(input())\n\nC = defaultdict(int, Counter(s))\nC_ = defaultdict(int)\n\nk_ = k\nfor char in al:\n    temp = min(C[char], k_)\n\n    C_[char] += temp\n    k_ -= temp\n\nfor i, el in enumerate(s):\n    if C_[el] > 0:\n        s[i] = ''\n        C_[el] -= 1\n\nprint(''.join(s))\n"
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
