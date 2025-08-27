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
        _SRC = "from bisect import bisect_left,bisect\n\n# ===================================== \u7d04\u6570\u306e\u30ea\u30b9\u30c8   \ndef enum_div(n):\n    ir=int(n**(0.5))+1\n    ret=[]\n    for i in range(1,ir):\n        if n%i == 0:\n            ret.append(i)\n            if (i!= 1) & (i*i != n):\n                ret.append(n//i)\n    return ret\n\nn,m=list(map(int,input().split()))\n\ndiv=enum_div(m)+[m]\ndiv.sort(reverse=True)\n\nrd=[0]*len(div)\nfor i in range(len(div)):\n    rd[i]=m//div[i]\n\nmm=bisect_left(rd,n)\n\nprint((div[mm]))\n"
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
