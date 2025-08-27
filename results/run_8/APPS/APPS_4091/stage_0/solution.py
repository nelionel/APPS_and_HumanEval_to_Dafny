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
        _SRC = "\ndef mi():\n\treturn map(int, input().split())\n\nn, k = mi()\na = list(mi())\nfor i in range(n):\n\ta[i] = [a[i],i]\n\na.sort(reverse= True)\n\na = a[:k]\ns = 0\nind = []\nfor i in a:\n\ts+=i[0]\n\tind.append(i[1])\nind.sort()\nfor i in range(k):\n\tind[i]+=1\nind1 = ind.copy()\nfor i in range(1,len(ind)):\n\tind[i]-=ind1[i-1]\nind[-1] = n-sum(ind[:k-1])\nprint (s)\nfor i in ind:\n\tprint (i, end = ' ')"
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
