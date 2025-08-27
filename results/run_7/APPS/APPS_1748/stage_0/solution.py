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
        _SRC = "n = int(input())\nvs = [int(x) for x in input().split()]\nts = [int(x) for x in input().split()]\n\nsumt = 0\nfor i, t in enumerate(ts):\n    vs[i]+=sumt\n    sumt+=t\n\nvs.sort()\n\ntl, tr = 0, 0\nil, ir = 0, 0\nfor ind, t in enumerate(ts): #check\n    tl = tr\n    tr += t\n    while ir < n and vs[ir] <= tr: ir += 1\n    cur_sum = 0\n    while il < ir:\n        cur_sum += vs[il]-tl\n        il+=1\n##    print(ir, tl, tr,  cur_sum)\n    cur_sum += t * ((n-ir) - (n-ind-1))\n    print(cur_sum, end=\" \")\n    \n"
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
