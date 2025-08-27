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
        _SRC = "#!/usr/bin/env python3\n\nM = 4 * 10**9 + 1\n\nn = int(input().strip())\nf = lambda t: (int(t[0]), t[1])\n# read and add far P points at both ends\nxcis = [(-M, 'P')] + [f(input().strip().split()) for _ in range(n)] + [(M, 'P')]\n\niPs = [i for i in range(len(xcis)) if (xcis[i][1] == 'P')]\niRs = [i for i in range(len(xcis)) if (xcis[i][1] == 'R')]\niBs = [i for i in range(len(xcis)) if (xcis[i][1] == 'B')]\n\nl = 0\n\nfor iiP in range(1, len(iPs)):\n\tiP0 = iPs[iiP - 1]\n\tiP1 = iPs[iiP]\n\tdRmax = 0\n\tdBmax = 0\n\t(xR, _) = xcis[iP0]\n\t(xB, _) = xcis[iP0]\n\tfor i in range(iP0 + 1, iP1 + 1):\n\t\t(x, c) = xcis[i]\n\t\tif c in 'RP':\n\t\t\tdRmax = max(dRmax, x - xR)\n\t\t\txR = x\n\t\tif c in 'BP':\n\t\t\tdBmax = max(dBmax, x - xB)\n\t\t\txB = x\n\td = xcis[iP1][0] - xcis[iP0][0]\n\tl += d + min(d, 2*d - dBmax - dRmax)\n\tif iiP in [1, len(iPs) - 1]:\n\t\tl -= d  # remove connections to extra P points\n\tiP0 = iP1\n\nif len(iPs) == 2:  # no P in original data\n\tl = (0 if (len(iRs) < 2) else (xcis[iRs[-1]][0] - xcis[iRs[0]][0]))\n\tl += (0 if (len(iBs) < 2) else (xcis[iBs[-1]][0] - xcis[iBs[0]][0]))\n\nprint (l)\n"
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
