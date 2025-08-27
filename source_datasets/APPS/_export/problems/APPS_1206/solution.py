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
        _SRC = "def p2pl(p1,p2,p3,p4,p5):\n    prob0 = (1-p1)*(1-p2)*(1-p3)*(1-p4)*(1-p5)\n    prob1 = p1*(1-p2)*(1-p3)*(1-p4)*(1-p5) + \\\n            p2*(1-p1)*(1-p3)*(1-p4)*(1-p5) + \\\n            p3*(1-p1)*(1-p2)*(1-p4)*(1-p5) + \\\n            p4*(1-p1)*(1-p2)*(1-p3)*(1-p5) + \\\n            p5*(1-p1)*(1-p2)*(1-p3)*(1-p4)\n    return 1-(prob1+prob0)\n\nn = int(input())\nc1 = input().split(' ')\nc1 = [int(c1[0]),int(c1[1])]\n\nc2 = input().split(' ')\nc2 = [int(c2[0]),int(c2[1])]\n\nif n >= 3:\n    c3 = input().split(' ')\n    c3 = [int(c3[0]),int(c3[1])]\nelse:\n    c3 = [0,0]\n\nif n >= 4:\n    c4 = input().split(' ')\n    c4 = [int(c4[0]),int(c4[1])]\nelse:\n    c4 = [0,0]\n\nif n >= 5:\n    c5 = input().split(' ')\n    c5 = [int(c5[0]),int(c5[1])]\nelse:\n    c5 = [0,0]\n\nans = 0\nfor x in range(1,10001):\n    p1 = min(1,max(c1[1]-x+1,0)/(c1[1]-c1[0]+1))\n    p2 = min(1,max(c2[1]-x+1,0)/(c2[1]-c2[0]+1))\n    p3 = min(1,max(c3[1]-x+1,0)/(c3[1]-c3[0]+1))\n    p4 = min(1,max(c4[1]-x+1,0)/(c4[1]-c4[0]+1))\n    p5 = min(1,max(c5[1]-x+1,0)/(c5[1]-c5[0]+1))\n    ans += p2pl(p1,p2,p3,p4,p5)\nprint(ans)\n"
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
