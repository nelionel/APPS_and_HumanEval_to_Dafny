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
        _SRC = "import math\nm,a,b=map(int,input().split())\ng=math.gcd(a,b)\na1=a//g\nb1=b//g\nalls=g*(a1+b1-1)\ndists=[0]+[-1]*(a1+b1-1)\ndist=0\nfar=0\nwhile dist!=b1:\n    if dist<b1:\n        dist+=a1\n        far=max(dist,far)\n    else:\n        dist-=b1\n    if dists[dist]==-1:\n        dists[dist]=far\ntot=0\nfor i in range(a1+b1):\n    if i*g<=m and dists[i]*g<=m:\n        tot+=(m+1-dists[i]*g)\nif alls<m:\n    mod=m%g\n    times=m//g\n    diff=times-a1-b1\n    tot1=g*(diff*(diff+1)//2)+(mod+1)*(diff+1)\n    tot+=tot1\nprint(tot)"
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
