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
        _SRC = "from sys import stdin\nfrom bisect import bisect_left\ndef read_bit(tree, idx):\n    s = 0\n    while idx > 0:\n        s += tree[idx]\n        idx -= (idx & -idx)\n    return s\ndef update_bit(tree, idx, val):\n    while idx < len(tree):\n        tree[idx] += val\n        idx += (idx & -idx)\n\nn,t=list(map(int,stdin.readline().split()))\na=[int(x) for x in stdin.readline().split()]\npref=[0]*n\npref[0]=a[0]\nfor i in range(1,n):\n    pref[i]=pref[i-1]+a[i]\npref.sort()\nbefore=ans=0\ntree=[0]*(n+2)\nfor i in range(n):\n    ind = bisect_left(pref, t + before)\n    if ind>0:\n        ans += ind-read_bit(tree, ind)\n    before += a[i]\n    before_ind=bisect_left(pref, before)\n    update_bit(tree, before_ind+1, 1)\nprint(ans)\n"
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
