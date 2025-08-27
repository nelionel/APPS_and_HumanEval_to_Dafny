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
        _SRC = "import sys\n\ninf = 1 << 30\n\ndef solve():\n    def check(mid):\n        tot = 1\n        line = 0\n        buf = 0\n\n        for ch in s:\n            buf += 1\n\n            if ch == ' ' or ch == '-':\n                if line + buf > mid:\n                    tot += 1\n\n                    if tot > k or buf > mid:\n                        return False\n\n                    line = buf\n                    buf = 0\n                else:\n                    line += buf\n                    buf = 0\n\n        if line + buf > mid:\n            tot += 1\n\n            if tot > k or buf > mid:\n                return False\n\n        return True\n\n    k = int(input())\n    s = input()\n\n    # binary-search\n    top = len(s)\n    btm = 0\n\n    while top - btm > 1:\n        mid = (top + btm) // 2\n\n        if check(mid):\n            top = mid\n        else:\n            btm = mid\n\n    ans = top\n\n    print(ans)\n\ndef __starting_point():\n    solve()\n__starting_point()"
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
