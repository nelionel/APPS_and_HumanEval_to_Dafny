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
        _SRC = "import sys\nn,m = [int(x) for x in input().split()]\n\ninp = []\ns = sys.stdin.read()\ni = 0\nwhile True:\n    while i<len(s) and s[i]<'-':i+=1\n    if i==len(s):break\n    j = i\n    while j<len(s) and not(s[j]<'-'):j+=1\n    inp.append(int(s[i:j]))\n    i = j\n\norder = sorted(range(n),key=lambda i:inp[2*i]-inp[2*i+1])\n\nscore = [0]*n\nval = sum(inp[1:2*n:2])\nfor ind in range(n):\n    i = order[ind]\n\n    # Do second problem together with order[:ind]\n    # Do first problem together with order[ind:]\n    score[i] += val + inp[2*i+1]*(ind-1) + inp[2*i]*(n-ind-1)\n    val += inp[2*i]-inp[2*i+1]\n\nfor _ in range(m):\n    u = inp[2*n+2*_]-1\n    v = inp[2*n+2*_+1]-1\n    s = min(inp[2*u]+inp[2*v+1],inp[2*v]+inp[2*u+1])\n    score[u] -= s\n    score[v] -= s\n\nsys.stdout.write(' '.join(str(x) for x in score))"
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
