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
        _SRC = "#scott http://codeforces.com/problemset/problem/291/A now? ok you start\n\nn = int(input())\narr = list(map (int, input().split())) #scott\n\n#for i in arr:\n#    print (i)\n\ncnt = 0 \nclast, llast = -1, -1 #scott wait we need to sort\n\narr = sorted(arr)\n\nbad = False #scott so now we just count # of pairs and make sure there's not 3 in a row right?ok\n#so a neat thing you can do is just for x in arr\nfor i in arr:\n    #print (i)\n    if i > 0: #scott so last was the last one, llast was the second last one\n        if i == clast :\n            cnt += 1 #scott\n            if clast == llast :\n                bad = True #scott your turn\n        llast = clast\n        clast = i #scott\nif bad == False:\n    print (cnt) #scott\nelse:\n    print(-1) #scott\n\n#darn ii'm getting RTE test 1\n"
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
