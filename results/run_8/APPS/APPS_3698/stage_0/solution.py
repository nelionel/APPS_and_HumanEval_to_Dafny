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
        _SRC = "# int(input())\n# [int(i) for i in input().split()]\n\ndef count_oper(x):\n    if x == 1: return(0)\n\n    res = 0\n    y = x\n    while y > 0:\n        if y % 2 == 1: res += 1\n        y = y//2\n\n    return(count_oper(res) + 1)\n\ndef solve(s,k):\n    \n    a = []\n    ones = []\n    for i in range(len(s)):\n        c= s[i]\n        a.append(int(c == '1'))\n        if c == '1': ones.append(i)\n\n    nones = len(ones)\n    n = len(a)\n\n    \n    if k == 0 :\n        print(1)\n        return\n    \n    if k == 1 and n != 1:\n        print(n-1)\n        return\n    \n    if n == 1:\n        if k > 0: print(0)\n        else: print(1)\n        return\n\n        #print(\"main\")\n    # compute binomial coeff-s:\n    c = []\n    c.append([0]*(n+1))\n    for n1 in range(1,n+1):\n        tmp = [0]*(n+1)\n        for m in range(n1+1):\n            #print(n1,m)\n            if m == 0 or m == n1: tmp[m] = 1\n            else:\n                tmp[m] = (c[n1-1][m-1] + c[n1-1][m]) % modulo\n        c.append(tmp)\n\n    ans = 0    \n    for m in range(1,n+1): # how many 1's should be in a special number?\n        if count_oper(m) == k-1: # m ones!\n            for j in range(min(nones,m)): # loop over 1's and add corrsponding bin coef\n              #  print(j, ones[j])\n                ans += (c[n - ones[j] - 1][m - j  ]) % modulo\n            if nones >= m: ans += 1\n\n    print(ans % modulo)\n\ns = input()\nk = int(input())\n\nmodulo = 10**9 + 7\n\nsolve(s,k)\n\n\n\n"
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
