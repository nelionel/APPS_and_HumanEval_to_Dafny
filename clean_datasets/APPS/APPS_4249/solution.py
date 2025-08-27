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
        _SRC = "n, m = [int(x) for x in input().split()]\na = [int(x) for x in input().split()]\na.sort(reverse=True)\n\ndef check(d):\n    s=0\n    for i in range(len(a)):\n        s+=max(0,a[i]-i//d)\n    return s>=m\nif sum(a)<m:\n    print(-1)\nelse:\n    l, r = 1,n\n    mid = l+r>>1\n    while l<r:\n        if check(mid):\n            r=mid\n        else:\n            l=mid+1\n        mid=l+r>>1\n    print(l)\n"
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
