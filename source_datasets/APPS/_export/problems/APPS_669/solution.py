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
        _SRC = "n,m=list(map(int,input().split()))\na=list(map(int,input().split()))\nimport bisect\na1,a2=[],[]\nn1=n//2\n\ndef sums1(i,sum=0):\n    if i==n1:\n        a1.append(sum)\n    else:\n        sums1(i+1,(sum+a[i])%m)\n        sums1(i+1,sum)\n        \ndef sums2(i,sum=0):\n    if i==n:\n        a2.append(sum)\n    else:\n        sums2(i+1,(sum+a[i])%m)\n        sums2(i+1,sum)\n\nsums1(0)\nsums2(n1)\n\nans=0\nend=len(a2)-1\n\na1=sorted(set(a1))\na2=sorted(set(a2))\nfor i in a2:\n    j=bisect.bisect_left(a1,m-i)\n    ans=max(ans,a1[j-1]+i)\nprint(ans)\n    \n    \n    \n    \n    \n"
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
