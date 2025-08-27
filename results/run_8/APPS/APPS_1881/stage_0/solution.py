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
        _SRC = "def getIntList():\n    return list(map(int, input().split()));\nn, k = getIntList();\np=getIntList();\nchoosed=[False]*256;\nleft=[i for i in range(256)];\nfor i, x in enumerate(p):\n    if not choosed[x]:\n        best=x;\n        #print(x-1, max(-1, x-k));\n        for j in range(x-1, max(-1, x-k), -1):\n            #print('try ',j)\n            if not choosed[j]:\n                best=j;\n            else:\n                if x-left[j]<k:\n                    best=left[j];\n                break;\n        #print('best=',best)\n        for j in range(best, x+1):\n            choosed[j]=True;\n            left[j]=best;\n    p[i]=left[x];\nprint(' '.join(map(str, p)));"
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
