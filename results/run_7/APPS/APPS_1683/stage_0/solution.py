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
        _SRC = "n = int(input())\n\ndef cal(X):\n    ans = 0\n    _len = len(X)\n    for i in range(_len):\n        ans += int(X[i]) * 100 ** (_len - 1 - i)\n    return ans * 11\n\nA = input().split()\ndef LOL(n):\n    if(n == ''):\n        return 0\n    else:\n        return int(n)\ncnt = [0 for i in range(11)]\nfor i in A:\n\tcnt[len(i)] += 1\n\nans = 0\nfor i in A:\n\t_len = len(i)\n\tfor j in range(1, 1+_len):\n\t\tans += cnt[j] * (2 * LOL(i[:_len - j]) * 100 ** j + cal(i[_len-j:]))\n\tfor j in range(_len+1, 11):\n\t    ans += cal(i) * cnt[j]\nprint(ans % 998244353)"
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
