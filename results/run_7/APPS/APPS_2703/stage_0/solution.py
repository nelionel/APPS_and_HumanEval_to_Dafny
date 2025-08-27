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
        _SRC = "# cook your dish here\nimport copy\nimport bisect\nn,q=list(map(int,input().split()))\n\na=list(map(int,input().split()))\n\na.sort()\nb=copy.copy(a)\nfor i in range(1,len(b)):\n b[i]+=b[i-1]\n##print(b)\nfor i in range(q):\n x=int(input())\n ans=bisect.bisect_left(a,x*2)\n if ans==0:\n  ans1=b[n-1]\n else:\n  ans1=b[n-1]-b[ans-1]\n print(ans1)\n"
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
