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
        _SRC = "\nimport sys\n#sys.stdin=open(\"data.txt\")\ninput=sys.stdin.readline\n\nn,p,q,r=map(int,input().split())\n\na=list(map(int,input().split()))\n\ns1=[a[i]*p for i in range(n)]\n\ns2=[]\nm=s1[0]\nfor i in range(n):\n    m=max(m,s1[i])\n    s2.append(m+a[i]*q)\n\ns3=[]\nm=s2[0]\nfor i in range(n):\n    m=max(m,s2[i])\n    s3.append(m+a[i]*r)\n\nprint(max(s3))"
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
