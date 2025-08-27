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
        _SRC = "n, a, r, m = map(int, input().split())\nh = list(map(int, input().split()))\nm = min(m, a+r)\n\ndef get(M):\n\tup = 0\n\tdw = 0\n\tfor e in h:\n\t\tif e > M:\n\t\t\tup += e - M\n\t\telse:\n\t\t\tdw += M - e\n\tans = m * min(dw, up)\n\tif dw > up:\n\t\tans += (dw - up) * a\n\telse:\n\t\tans += (up - dw) * r\n\treturn ans\n\n\nL = 0\nR = int(1e9)\nmn = int(1e18)\n\nwhile R - L > 10:\n\tM1 = L + (R - L) // 3\n\tM2 = R - (R - L) // 3\n\tV1 = get(M1)\n\tV2 = get(M2)\n\tmn = min(mn, V1)\n\tmn = min(mn, V2)\n\tif V1 < V2:\n\t\tR = M2\n\telif V2 < V1:\n\t\tL = M1\n\telse:\n\t\tL = M1\n\t\tR = M2\n\nfor it in range(L, R+1):\n\tmn = min(mn, get(it))\n\nprint(mn)"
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
