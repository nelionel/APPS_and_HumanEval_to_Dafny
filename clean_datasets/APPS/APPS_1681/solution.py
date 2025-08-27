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
        _SRC = "n = input().rstrip()\nm = input().rstrip()\ncnt1 = [0] * 26\ncnt2 = [0] * 26\nfor i in n:\n    cnt1[ord(i) - ord(\"a\")] += 1\nfor i in m:\n    cnt2[ord(i) - ord(\"a\")] += 1\nres = 0\nfor i in range(26):\n    a1 = cnt1[i]\n    a2 = cnt2[i]\n    if a1 == 0 and a2 != 0:\n        print(-1)\n        return\n    res += min(a1, a2)\nprint(res)"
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
