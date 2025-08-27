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
        _SRC = "import sys\ninput = sys.stdin.readline\nfrom bisect import bisect_right as br\nP = 10**9+7\nN = int(input())\nX = []\nmaxinn = 0\nfor _ in range(N):\n    a, b = list(map(int, input().split()))\n    maxinn = max(maxinn, b)\n    X.append((a, b))\nX = sorted(X)\nOUT = [0]\nVOL = [0]\nCNT = [1]\n\nfor out, inn in X:\n    i = br(OUT, inn) - 1\n    vol = VOL[i] + out - inn\n    if OUT[-1] != out:\n        OUT.append(out)\n        VOL.append(VOL[-1] if len(CNT)>1 else 0)\n        CNT.append(CNT[-1] if len(CNT)>1 else 0)\n    \n    if VOL[-1] < vol:\n        VOL[-1] = vol\n        CNT[-1] = CNT[i]\n    elif VOL[-1] == vol:\n        CNT[-1] += CNT[i]\n        CNT[-1] %= P\n\nmi = min([OUT[i]-VOL[i] for i in range(len(CNT)) if OUT[i] > maxinn])\nprint(sum([CNT[i] for i in range(len(CNT)) if OUT[i] > maxinn and OUT[i]-VOL[i] == mi])%P)\n"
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
