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
        _SRC = "import sys\nn=int(input())\nf={\n 'AND':(lambda a:a[0]&a[1]),\n 'OR':(lambda a:a[0]|a[1]),\n 'XOR':(lambda a:a[0]^a[1]),\n 'NOT':(lambda a:a[0]^1),\n}\ng={'0':(lambda a:0), '1':(lambda a:1)}\nd=[(g[v[0]],[]) if o=='IN' else (f[o],[int(a)-1 for a in v]) for o,*v in map(str.split,sys.stdin.read().strip().split('\\n'))]\nt=[0]\nfor i in t:\n t.extend(d[i][1])\nv=[0 for _ in range(n)]\nfor i in t[::-1]:\n o,a=d[i]\n v[i]=o([v[x] for x in a])\nf=[0 for _ in range(n)]\nf[0]=1\nfor i in t:\n if f[i]<1: continue\n o,a=d[i]\n b=[v[x]for x in a]\n assert o(b)==v[i]\n for j,k in enumerate(a):\n  b[j]^=1\n  f[k]=(o(b)!=v[i])\n  b[j]^=1\nprint(''.join(str(f[i]^v[0]) for i in range(n) if not d[i][1]))"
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
