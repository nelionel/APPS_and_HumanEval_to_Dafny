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
        _SRC = "def main():\n    mod = 10**9 + 7\n    s = input()\n    n = len(s)\n\n    a_num = 0\n    c_num = s.count('C')\n    q_num = 0\n    q_cnt = s.count('?')\n\n    pow3, pow2, pow1, pow0 = 0, 0, 0, 0\n    if q_cnt >= 3:\n        pow3 = pow(3, q_cnt-3, mod)\n        pow2 = pow3 * 3 % mod\n        pow1 = pow2 * 3 % mod\n        pow0 = pow1 * 3 % mod\n    elif q_cnt == 2:\n        pow2 = 1\n        pow1 = 3\n        pow0 = 9\n    elif q_cnt == 1:\n        pow1 = 1\n        pow0 = 3\n    else:\n        pow0 = 1\n\n    ans = 0\n    for x in s:\n        if x == 'A':\n            a_num += 1\n        elif x == 'B':\n            ans += pow0 * a_num * c_num\n            ans += pow1 * (q_num * c_num + a_num * (q_cnt - q_num))\n            ans += pow2 * (q_num) * (q_cnt - q_num)\n            ans %= mod\n        elif x == 'C':\n            c_num -= 1\n        else:\n            ans += pow1 * a_num * c_num\n            ans += pow2 * (q_num * c_num + a_num * (q_cnt - q_num - 1))\n            ans += pow3 * (q_num) * (q_cnt - q_num - 1)\n            ans %= mod\n            q_num += 1\n\n    print(ans)\n\nmain()"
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
