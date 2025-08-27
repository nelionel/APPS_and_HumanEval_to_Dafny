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
        _SRC = "\n# add 0,4,9,49\n# this is a stupid solution\n\nimport sys\n#sys.stdin=open(\"data.txt\")\ninput=sys.stdin.readline\n\nn=int(input())\n\n# do a stupid approach\ndp=[0]*150\ns=set([0])\nfor i in range(150):\n    dp[i]=len(s)\n    s2=set(s)\n    for j in s:\n        s2.add(j+4)\n        s2.add(j+9)\n        s2.add(j+49)\n    s=s2\n\nif 0:\n    for i in range(100):\n        if dp[i+49]-dp[i]!=2401:\n            print(i)\n\nif n<150: print(dp[n])\nelse:\n    stuff=(n//49)\n    while n-stuff*49+49<150: stuff-=1\n    print(dp[n-stuff*49]+2401*stuff)"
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
