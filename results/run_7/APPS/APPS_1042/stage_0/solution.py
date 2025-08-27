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
        _SRC = "import sys\n\nx,y = list(map(int, input().strip().split()))\n\nif y % x != 0:\n    print(0)\n    return\n\nMOD = 10**9 + 7\n\nK = y//x\n\ndef multiply(A,b, MOD):\n    n, m = len(A), len(b[0])\n    matrika = [[0 for _ in range(m)] for _ in range(n)]\n    for i in range(n):\n        for j in range(m):\n            vsota = 0\n            for k in range(len(A[0])):\n                vsota += A[i][k]*b[k][j]\n            matrika[i][j] = vsota % MOD\n    return matrika\n\ndef copy(mat):\n    return [e[:] for e in mat]\n\ndef fib(n):\n    if n == 0:\n        return 0\n    if n == 1:\n        return 1\n    if n == 2:\n        return 1\n    matrika = [[1,1],[1,0]]\n\n    pripravi = dict()\n    pripravi[1] = copy(matrika)\n    s = 1\n\n    pot = [1]\n\n    working = copy(matrika)\n    \n    while s <= n:\n        working = multiply(working,working,MOD)\n        s*= 2\n        pripravi[s] = copy(working)\n        pot.append(s)\n\n    manjka = n-2\n    pointer = len(pot) - 1\n    while manjka > 0:\n        if pot[pointer] > manjka:\n            pointer -= 1\n        else:\n            matrika = multiply(matrika, pripravi[pot[pointer]], MOD)\n            manjka -= pot[pointer]\n\n    v = [[1],[0]]\n\n    return multiply(matrika, v, MOD)[0][0]\n\nmemo2 = dict()\ndef find(y):\n    if y in memo2:\n        return memo2[y]\n    ALL = (pow(2, y - 1, MOD)) % MOD\n\n    k = 2\n    while k*k <= y:\n        if y % k == 0:\n            if k*k != y:\n                ALL -= find(y//k)\n                ALL -= find(k)\n            else:\n                ALL -= find(k)\n        k += 1\n        #print(k, ALL)\n\n    if y != 1:\n        ALL -= 1\n\n    memo2[y] = ALL % MOD\n    return ALL % MOD\n\nprint(find(K) % MOD)\n\n\ndef gcd(x,y):\n    if x == 0:\n        return y\n    if y > x:\n        return gcd(y,x)\n    if x % y == 0:\n        return y\n    return gcd(y, x % y)\n\n\nmemo = dict()\ndef brute(k, gc):\n    if (k,gc) in memo:\n        return memo[k,gc]\n    if k == 0:\n        if gc:\n            return 1\n        else:\n            return 0\n    ALL = 0\n    for i in range(1, k + 1):\n        ALL += brute(k-i,gcd(gc,i))\n    memo[k, gc] = ALL\n    return ALL\n\n#print(brute(K,0) % MOD)\n            \n"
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
