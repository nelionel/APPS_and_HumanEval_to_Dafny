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
        _SRC = "\nimport sys\n#sys.stdin=open(\"data.txt\")\ninput=sys.stdin.readline\n\nn,x=map(int,input().split())\n\ndef mult(a,b):\n    # compute a*b\n    c=[0]*128\n    for i in range(128):\n        for j in range(128):\n            c[i^j]+=a[i]*b[j]\n    return c\n\ndef quickpow(a,b):\n    # compute a**b\n    if b==1:\n        return a\n    if b&1:\n        return mult(quickpow(mult(a,a),b//2),a)\n    return quickpow(mult(a,a),b//2)\n\nprob=list(map(float,input().split()))\nprob+=[0.0]*(128-len(prob))\n\nprint(\"%.9f\"%(1-quickpow(prob,n)[0]))"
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
