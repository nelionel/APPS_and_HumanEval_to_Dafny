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
        _SRC = "H, W = list(map(int, input().split()))\nSs = [input() for _ in range(H)]\n\n# \u884c\u306e\u5165\u308c\u66ff\u3048\u30d1\u30bf\u30fc\u30f3\u3092\u751f\u6210\u3059\u308b\uff08\u4e2d\u592e\u4ed8\u8fd1\u304b\u3089\u57cb\u3081\u3066\u3044\u304f\uff09\ndef dfs(iR):\n    # \u5168\u3066\u57cb\u307e\u3063\u305f\u3089\u3001\u5224\u5b9a\u306b\u79fb\u308b\n    if iR < 0:\n        return check()\n\n    # \u672a\u4f7f\u7528\u306e\u884c\u3092\u691c\u7d22\u3059\u308b\n    iF = flgs.index(False)\n    Rs[iR] = iF - offset\n    flgs[iF] = True\n\n    # \u30da\u30a2\u306e\u76f8\u624b\u3092\u6c7a\u3081\u3066\u3001\u6b21\u306e\u30da\u30a2\u751f\u6210\u306b\u79fb\u308b\n    ans = False\n    for iF2, flg in enumerate(flgs):\n        if not flg:\n            Rs[H - 1 - iR] = iF2 - offset\n            flgs[iF2] = True\n            ans = ans or dfs(iR - 1)\n            flgs[iF2] = False\n\n    flgs[iF] = False\n\n    return ans\n\n\n# \u4e0e\u3048\u3089\u308c\u305f\u884c\u306e\u5165\u308c\u66ff\u3048\u30d1\u30bf\u30fc\u30f3\u306b\u5bfe\u3057\u3066\u3001\u5217\u306e\u5165\u308c\u66ff\u3048\u306e\u307f\u3067\u70b9\u5bfe\u79f0\u306b\u3067\u304d\u308b\u304b\u3092\u5224\u5b9a\u3059\u308b\ndef check():\n\n    Ts = [Ss[R] for R in Rs]\n    Ts = list(map(list, list(zip(*Ts))))\n\n    # (W+1)/2\u5217\u76ee\u3092\u4f7f\u7528\u53ef\u80fd\u304b\u3069\u3046\u304b\n    if W % 2: flgCenter = True\n    else: flgCenter = False\n\n    # \u5404\u5217\u306b\u5bfe\u3057\u3066\u3001\u51e6\u7406\u3092\u884c\u3046\n    Used = [False] * W\n    for j, T in enumerate(Ts):\n        if Used[j]: continue\n        for j2, T2 in enumerate(Ts[j + 1:], j + 1):\n            # \u4e0a\u4e0b\u53cd\u8ee2\u3057\u305f\u3088\u3046\u306a\u672a\u4f7f\u7528\u306e\u5217\u304c\u5b58\u5728\u3059\u308b\u306a\u3089\u3070\u3001\u6b21\u306e\u5217\u3078\n            if not Used[j2] and T[::-1] == T2:\n                Used[j2] = True\n                break\n        else:\n            # \u81ea\u8eab\u304c\u4e0a\u4e0b\u5bfe\u79f0\u3001\u304b\u3064\u3001(W+1)/2\u5217\u76ee\u3092\u4f7f\u7528\u53ef\u80fd\u306a\u3089\u3070\u3001\u6b21\u306e\u5217\u3078\n            if T[::-1] == T and flgCenter == True:\n                flgCenter = False\n            else:\n                # \u3053\u306e\u5165\u308c\u66ff\u3048\u30d1\u30bf\u30fc\u30f3\u3067\u306f\u4e0d\u53ef\u80fd\u3068\u5224\u5b9a\n                return False\n\n    return True\n\n\nif H % 2:\n    # H\u304c\u5947\u6570\u306a\u3089\u3070\u3001\u5148\u982d\u306b\u30c0\u30df\u30fc\u3092\u4ed8\u52a0\n    flgs = [False] * (H + 1)\n    offset = 1\nelse:\n    flgs = [False] * H\n    offset = 0\n\nRs = [-1] * H\nif dfs((H - 1) // 2):\n    print('YES')\nelse:\n    print('NO')\n"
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
