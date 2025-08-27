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
        _SRC = "n, k = [int(i) for i in input().split()]\n\ndic = dict()\n\ns = list(input())\n\ni = 0\nwhile i<n:\n    j = 1\n    while i+j < n and s[i] == s[i+j]:\n        j+=1\n    if s[i] not in dic:\n        dic[s[i]] = []\n    dic[s[i]].append(j)\n    i += j\nans = 0\n\nfor i in list(dic.keys()):\n    ct = 0\n    for j in dic[i]:\n        ct+=(j//k)\n    ans = max(ans, ct)\n    #if min(dic[i]) >= k:\n        #ans = max(ans, min(dic[i]))\n\nprint(ans)\n"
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
