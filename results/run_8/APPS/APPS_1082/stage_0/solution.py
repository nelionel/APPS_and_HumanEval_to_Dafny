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
        _SRC = "def getmask(x):\n    ans = 0\n    for i in range(2, x + 1):\n        while x % (i * i) == 0:\n            x //= i * i\n        if x % i == 0:\n            ans ^= 1 << i\n            x //= i\n    return ans\n\ndef main():\n    maxn = 71\n    n = int(input())\n    a = [int(i) for i in input().split()]\n    cnt = [0] * maxn\n    for i in a:\n        cnt[i] += 1\n    masks = {}\n    for i in range(1, maxn):\n        if cnt[i]:\n            masks[getmask(i)] = masks.get(getmask(i), 0) + cnt[i]\n    while len(masks) > 1 or 0 not in masks:\n        if not masks:\n            print(0)\n            return\n        fixed = max(masks.keys())\n        for i in list(masks.keys()):\n            if i ^ fixed < i:\n                masks[i ^ fixed] = masks.get(i ^ fixed, 0) + masks[i]\n                masks[i] = 0\n        masks[0] = masks.get(0, 0) + masks[fixed] - 1\n        masks[fixed] = 0\n        masks = {i: j for i, j in list(masks.items()) if j > 0}\n    print(pow(2, masks[0], 10**9+7) - 1)\n    \n    \n    \nmain()\n"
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
