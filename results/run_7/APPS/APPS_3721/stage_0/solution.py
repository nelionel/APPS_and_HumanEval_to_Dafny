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
        _SRC = "import sys\nn,m,q=map(int,input().split())\np=[-1]*(n+m)\nr=[0]*(n+m)\ndef par(i):\n if p[i]==-1: return i\n p[i]=par(p[i])\n return p[i]\ndef merge(a,b):\n a,b=par(a),par(b)\n if a==b: return 0\n if r[a]<r[b]:p[a]=b\n elif r[b]<r[a]:p[b]=a\n else:p[a]=b;r[b]+=1\n return 1\nv=n+m\nfor l in sys.stdin.read().strip().split('\\n') if q else []:\n a,b=map(int,l.split())\n v-=merge(a-1,b-1+n)\nprint(v-1)"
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
