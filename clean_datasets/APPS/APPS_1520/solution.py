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
        _SRC = "t = [0] * 26\n\n\ndef get_k(c):\n    return ord(c) - ord('a')\n\n\ndef analyze(s):\n    length_of_str = len(s)\n    pos = 0\n    beauty_table = [0] * 26\n    for i in range(1, length_of_str):\n        if s[i] != s[pos]:\n            k = get_k(s[pos])\n            beauty_table[k] = max(beauty_table[k], i - pos)\n\n            pos = i\n    k = get_k(s[pos])\n    beauty_table[k] = max(beauty_table[k], length_of_str - pos)\n\n    pos = 0\n    while pos < length_of_str and s[pos] == s[0]:\n        pos += 1\n    left_beauty = pos\n    pos = length_of_str - 1\n    while pos > 0 and s[pos] == s[length_of_str - 1]:\n        pos -= 1\n    right_beauty = length_of_str - pos - 1\n    return beauty_table, left_beauty, right_beauty\n\n\nr = []\nfor _ in range(int(input())):\n    p = input()\n    if all(x == p[0] for x in p):  # pure\n        k = get_k(p[0])\n        for i in range(26):\n            if i == k:\n                t[i] = len(p) * (t[i] + 1) + t[i]\n            else:\n                t[i] = min(1, t[i])\n    else:\n        for i in range(26):\n            t[i] = min(1, t[i])\n\n        bt, lb, rb = analyze(p)\n        lk, rk = get_k(p[0]), get_k(p[-1])\n\n        if lk == rk:\n            t[lk] = lb + rb + t[lk]\n        else:\n            t[lk], t[rk] = t[lk] + lb, t[rk] + rb\n        for i in range(26):\n            t[i] = max(t[i], bt[i])\n    # r.append(max(t))\n    # print('\\ntableInfo: ', end= ' ')\n    # for i in range(26):\n    #     print('{}:{}/'.format(chr(i + ord('a')), t[i]), end=' ')\n    # print('')\n# print(' '.join(map(str, r)))\nprint(max(t))\n"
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
