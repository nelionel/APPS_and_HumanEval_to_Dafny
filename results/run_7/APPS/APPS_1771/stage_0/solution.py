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
        _SRC = "#      Codeforces Round #487 (Div. 2)import collections\nfrom functools import cmp_to_key\n#key=cmp_to_key(lambda x,y: 1 if x not in y else -1 )\n\nimport sys\ndef getIntList():\n    return list(map(int, input().split()))    \nimport bisect\n \n            \n    \nN,L,WM  = getIntList()\n\nz = {}\nz[-1] = {1:[], -1:[]}\nz[0] = {1:[], -1:[]}\nz[1] = {1:[], -1:[]}\nfor i in range(N):\n    x0,v = getIntList()\n    t = (x0,v)\n    if x0+L <=0:\n        z[-1][v].append(t)\n    elif x0>=0:\n        z[1][v].append(t)\n    else:\n        z[0][v].append(t)\nres = 0\n\nres += len(z[-1][1] ) * len(z[ 1][-1] )\nres += len(z[0][1] ) * len(z[ 1][-1] )\nres += len(z[-1][1] ) * len(z[ 0][-1] )\n\nif WM==1:\n    print(res)\n    return\n\nz[1][-1].sort()\nz[-1][1].sort()\n#print(z[-1][1])\ntn = len(z[1][-1])\nfor t in z[1][1]:\n    g = (-WM-1) * t[0] / (-WM+1) - L\n    g = max(g, t[0]+ 0.5)\n    p = bisect.bisect_right(z[1][-1], (g,2) )\n    res +=  tn-p \n    \ntn = len(z[-1][1])\nfor t in z[-1][-1]:\n    g = (WM+1) * (t[0] + L)/ (WM-1)\n    g = min(g, t[0] - 0.1)\n    \n    p = bisect.bisect_left(z[-1][1], (g,-2) )\n    res +=  p \n\nprint(res)\n"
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
