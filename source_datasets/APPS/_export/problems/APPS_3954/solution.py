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
        _SRC = "def solve(a,l,r,k):\n    out = sorted(a[:l]+a[r:],reverse=True)\n    inside = sorted(a[l:r])\n    cur = sum(a[l:r])\n    for i in range(min(k,len(inside),len(out))):\n        if out[i] > inside[i]:\n            cur += out[i]-inside[i]\n        else:\n            break\n    return cur\n\nn,k = [int(x) for x in input().split()]\na = [int(x) for x in input().split()]\nassert len(a) == n\n\nbest = a[0]\nfor l in range(n):\n    for r in range(l+1,n+1):\n        cur = solve(a,l,r,k)\n        if cur > best:\n            best = cur\n\nprint(best)\n"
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
