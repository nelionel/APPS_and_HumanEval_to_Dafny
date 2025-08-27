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
        _SRC = "n,k=map(int,input().split())\npoints=[]\nfor _ in range(n):\n    x,y=map(int,input().split())\n    points.append((x,y))\npoints.sort()\nans=float('inf')\nfor i in range(n-k+1):\n    for j in range(i+k-1,n):\n        y_sorted=sorted(points[i:j+1],key=lambda x:x[1])\n        height_min=float('inf')\n        for l in range(j-i-k+2):\n            height_min=min(height_min,y_sorted[l+k-1][1]-y_sorted[l][1])\n            ans=min(ans,(points[j][0]-points[i][0])*height_min)\nprint(ans)"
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
