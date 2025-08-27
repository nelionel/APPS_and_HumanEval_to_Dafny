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
        _SRC = "n,k = list(map(int, input().split()))\nb = list(map(int,input().split()))\n\nSSSSSSSSSS = input()\n\nINF = 1000*1000*1000+123\nRRRR = [];\nWWWWWWW = [];\nOOOOOOOOO = [];\n\nfor i in range(n):\n    if SSSSSSSSSS[i] == 'R':\n        RRRR.append(b[i])\n    elif SSSSSSSSSS[i] == 'W':\n        WWWWWWW.append(b[i])\n    else:\n        OOOOOOOOO.append(b[i])\n\n\n\nWWWWWWW.sort()\n\nRRRR.sort()\nWWWWWWW.reverse()\nRRRR.reverse()\nOOOOOOOOO.sort()\nOOOOOOOOO.reverse()\n\nif k == 1:\n    print(-1)\n    return\n\n\ndef cccmcmc(A, B):\n    qanakA = len(A);\n    qanakB = len(B);\n\n    pA = [0 for i in range(qanakA)]\n    pB = [0 for i in range(qanakB)]\n    pB[0] = B[0]\n    pA[0] = A[0]\n\n    for i in range(1,qanakA):\n        pA[i] = pA[i-1] + A[i];\n    for i in range(1,qanakB):\n        pB[i] = pB[i-1] + B[i];\n\n    res = -1\n\n    for i in range(1,min(qanakA+1,k)):\n        aic = pA[i-1]\n        bepetk = k-i\n        if bepetk <= 0 or bepetk > qanakB: continue\n        bic = pB[bepetk-1]\n        res = max(res,aic+bic)\n    return res\n\n\nres = -1\n\nif len(WWWWWWW) > 0 and len(OOOOOOOOO)> 0:\n    res = max(res, cccmcmc(WWWWWWW, OOOOOOOOO))\nif len(RRRR) > 0 and len(OOOOOOOOO)> 0:\n    res = max(res, cccmcmc(RRRR, OOOOOOOOO))\n\nprint(res)\n"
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
