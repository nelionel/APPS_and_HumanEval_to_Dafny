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
        _SRC = "n,k,a = map(int,input().split())\nm = int(input())\nx = [int(y) for y in input().split()]\n\ndef check(K):\n    used = [0]*(n+1)\n    for i in range(K):\n        used[x[i]] = 1\n    for i in range(1,n+1):\n        used[i]+=used[i-1]\n    have = 0\n    i = a\n    while i<n+1:\n        if used[i]-used[i-a]==0:\n            have+=1\n            i+=a\n        i+=1\n    return have>=k\n\nif check(m):\n    print(-1)\nelse:\n    low = -1\n    high = m\n    while high-low>1:\n        if check((low+high+1)//2):\n            low = (low+high+1)//2\n        else:\n            high = (low+high+1)//2\n    print(high)"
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
