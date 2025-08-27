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
        _SRC = "r,n = [int(x) for x in input().split()]\ncells = [[int(x) for x in input().split()] for i in range(n)]\ncells.sort()\n#print(cells)\nout = False\n\nres = {True:\"WIN\",False:\"LOSE\"}\n\nif len(cells) == 0: print(res[r%2 == 1])\nelse:\n    out = False\n    #print(cells[0][0] > 1)\n    #print(cells[-1][0] < r)\n    for i in range(1,n):\n        out ^= ((cells[i][0]-cells[i-1][0]-1)%2) ^ (cells[i][1] != cells[i-1][1])\n    dif = abs((cells[0][0]-1)-(r-cells[-1][0]))\n    #print(out,dif)\n    hi,lo = max(cells[0][0]-1,r-cells[-1][0]),min(cells[0][0]-1,r-cells[-1][0])\n    #print(out,dif,lo,hi)\n    if lo > 1:\n        if dif == 0:\n            print(res[out])\n        elif dif == 1 and lo % 2 == 0:\n            print(res[not out])\n        else:\n            print(res[True])\n    elif lo == 0:\n        if hi == 0: print(res[out])\n        elif hi == 1:\n            print(res[not out])\n        else:\n            print(res[True])\n    elif lo == 1:\n        if hi == 1:\n            print(res[out])\n        else:\n            print(res[True])\n"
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
