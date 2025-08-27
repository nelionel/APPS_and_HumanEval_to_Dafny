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
        _SRC = "import sys\nfrom sys import stdin\n\nimport bisect\n\ndef LIS(lis , end):\n\n    seq = []\n\n    for c in lis:\n        ind = bisect.bisect_right(seq,c)\n\n        if ind == len(seq):\n            seq.append(c)\n        else:\n            if ind != 0:\n                seq[ind] = c\n\n    return bisect.bisect_right(seq,end)\n\ntt = 1\n\nfor loop in range(tt):\n\n    n,k = list(map(int,stdin.readline().split()))\n    a = list(map(int,stdin.readline().split()))\n    b = list(map(int,stdin.readline().split()))\n\n    a = [float(\"-inf\")] + a + [float(\"inf\")]\n    b = [0] + b + [n+1]\n    for i in range(n+2):\n        a[i] -= i\n\n    for i in range(len(b)-1):\n        if a[b[i]] > a[b[i+1]]:\n            print(-1)\n            return\n\n    ans = n+1\n    for i in range(len(b)-1):\n        now = LIS(a[ b[i]:b[i+1] ] , a[b[i+1]])\n        ans -= now\n\n    print (ans)\n"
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
