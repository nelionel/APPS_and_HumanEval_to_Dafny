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
        _SRC = "def num(s):\n    ans1 = [0]*n\n    for q in range(n):\n        ans1[q] = s[q] == 'a'\n    sum1 = 0\n    for q in range(n):\n        w = sum1*(s[q] == 'b')\n        sum1 += ans1[q]\n        ans1[q] = w\n    sum1 = 0\n    for q in range(n):\n        w = sum1*(s[q] == 'c')\n        sum1 += ans1[q]\n        ans1[q] = w\n    sum1 = 0\n    for q in range(n):\n        sum1 += ans1[q]\n    return sum1 % C\n\n\nn = int(input())\ns = list(input())\nC, k = 10**9+7, 0\nans, ans1, deg = [0]*n, [0]*n, [1]\nfor q in range(n):\n    deg.append(deg[-1]*3 % C)\n    k += s[q] == '?'\nif k == 0:\n    print(num(s))\nelif k == 1:\n    ans = 0\n    for q in range(n):\n        if s[q] == '?':\n            for q1 in ['a', 'b', 'c']:\n                s[q] = q1\n                ans += num(s)\n            break\n    print(ans % C)\nelif k == 2:\n    ans = 0\n    ind1 = ind2 = -1\n    for q in range(n):\n        if s[q] == '?' and ind1 == -1:\n            ind1 = q\n        elif s[q] == '?':\n            ind2 = q\n    for q in ['aa', 'ab', 'ac', 'ba', 'bb', 'bc', 'ca', 'cb', 'cc']:\n        s[ind1], s[ind2] = q[0], q[1]\n        ans += num(s)\n    print(ans % C)\nelse:\n    ans = 0\n    for q1 in ['???', '??c', '?b?', '?bc', 'a??', 'a?c', 'ab?', 'abc']:\n        t = q1.count('?')\n        ans1 = [0] * n\n        for q in range(n):\n            ans1[q] = (s[q] == q1[0])*deg[k-t]\n        sum1 = 0\n        for q in range(n):\n            w = sum1 * (s[q] == q1[1])\n            sum1 += ans1[q]\n            ans1[q] = w % C\n        sum1 = 0\n        for q in range(n):\n            w = sum1 * (s[q] == q1[2])\n            sum1 += ans1[q]\n            ans1[q] = w % C\n        sum1 = 0\n        for q in range(n):\n            sum1 += ans1[q]\n        ans += sum1\n    print(ans % C)\n"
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
