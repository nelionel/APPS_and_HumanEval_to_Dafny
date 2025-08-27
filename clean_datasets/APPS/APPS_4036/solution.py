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
        _SRC = "\n\"\"\"\n\nb[i] = a[i] - i - 1\n\nb[i] <= b[i+1] < 2b[i] + i - 1\n\nsum(b) == r\n\"\"\"\n\ndef solve(n, k):\n\n    r = n - k*(k+1)//2\n    if r < 0:\n        return None\n\n    b0 = r//k\n\n    r -= b0*k\n\n    seq = [None]*k\n    seq[0] = b0\n    b = b0\n\n    for i in range(1,k):\n        bn = b*2 + i - 1\n\n        h = r//(k-i)\n        if h > 0:\n            if h+b > bn:\n                h = bn - b\n            r -= h*(k-i)\n            b = h+b\n        seq[i] = b\n    if r != 0:\n        return None\n    A = [b+i+1 for i,b in enumerate(seq)]\n    return A\n\n\ndef main():\n    n,k = map(int,input().split())\n    res = solve(n,k)\n    if res is None:\n        print('NO')\n    else:\n        print('YES')\n        print(*res)\nmain()"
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
