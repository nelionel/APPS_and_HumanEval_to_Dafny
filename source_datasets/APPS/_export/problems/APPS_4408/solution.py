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
        _SRC = "\nfrom queue import Queue\nimport sys\nimport math\nimport os.path\n\n# CONFIG\nsys.setrecursionlimit(10**9)\n\n# LOG\ndef log(*args, **kwargs):\n    print(*args, file=sys.stderr, **kwargs)\n\n\n# INPUT\ndef ni():\n    return list(map(int, input().split()))\n\n\ndef nio(offset):\n    return [int(x) + offset for x in input().split()]\n\n\ndef nia():\n    return list(map(int, input().split()))\n\n\n# CONVERT\ndef toString(aList, sep=\" \"):\n    return sep.join(str(x) for x in aList)\n\n\ndef mapInvertIndex(aList):\n    return {k: v for v, k in enumerate(aList)}\n\ndef countMap(arr):\n    m = {}\n    for x in arr:\n        m[x] = m.get(x,0) + 1\n    return m\n\ndef sortId(arr):\n    return sorted(list(range(arr)), key=lambda k: arr[k])\n\n# MAIN\n\nn, k = ni()\nc = nia()\nf = nia()\nh = [0] + (nia())\n\ncc = countMap(c)\ncf = countMap(f)\n\nn1 = n+1\nk1 = k+1\n\nnk1 = n*k+1\ndp = [[0]*nk1 for _ in range(n1)]\n\n\nfor ni in range(1,n1):\n    for ki in range(1,nk1):\n        mficount = min(k,ki) + 1        \n        for kii in range(mficount):\n            # log(ni,ki, kii, dp[ni][ki], dp[ni-1][ki-kii] + h[kii])\n            dp[ni][ki] = max(dp[ni][ki], dp[ni-1][ki-kii] + h[kii])\n    # log(dp[ni])\n\n# log(n,k)\n# log(\"c\", cc)\n# log(\"f\", cf)\n# log(\"h\", h)\n# log(dp)\n\nres = 0\n\n\nfor fk,fv in list(cf.items()):\n    # log(fk, fv, cc.get(fk,0))\n    res += dp[fv][cc.get(fk,0)]\n\nprint(res)\n"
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
