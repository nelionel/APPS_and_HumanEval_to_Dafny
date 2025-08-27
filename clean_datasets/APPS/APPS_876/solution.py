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
        _SRC = "n,k = list(map(int,input().split()));\na = list(map(int,input().split()));\n\nif max(a) >= k:\n    print(0)\n    return\n\nlx = 0\nwhile a[lx] == 0:\n    lx+=1\n\nlo,hi = 1,k\n\ndef can(x):\n    bc = 1\n    tot = 0\n    for i in range(n-lx):\n        if(bc >= k):\n            return True\n        tot += bc*a[n-1-i]\n        bc *= (x+i)\n        bc = bc//(i+1)\n        if(tot >= k):\n            return True\n    return tot >= k\n\nwhile lo < hi :\n    mid = (lo+hi)//2\n    cancan = can(mid)\n    #print(mid,cancan)\n    if cancan : hi = mid\n    else : lo = mid + 1\n\nprint(lo)\n"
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
