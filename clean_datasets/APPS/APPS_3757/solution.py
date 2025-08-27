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
        _SRC = "import math\n\ndef get_cnt(res):\n    n = 1 + math.floor(math.sqrt(2 * res))\n    if n * (n-1) / 2 == res:\n        return n\n    else:\n        return -1\n        \ndef calc():\n    cnt = list(map(int, input().split()))\n    if cnt == [0,0,0,0]:\n        return '0'\n\n    a = get_cnt(cnt[0])\n    b = get_cnt(cnt[3])\n\n    if cnt == [0,0,0,cnt[3]]:\n        a = 0\n    if cnt == [cnt[0],0,0,0]:\n        b = 0\n\n    if a == -1 or b == -1 or (a * b) != (cnt[1] + cnt[2]):\n        return \"Impossible\"\n\n    ans = ['0'] * (a + b)\n    i = 0\n    while b > 0:\n        while cnt[1] >= b:\n            i = i + 1\n            cnt[1] -= b\n        b -= 1\n        ans[i] = '1'\n        i += 1\n    return ''.join(ans)\n            \n\nprint(calc())\n"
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
