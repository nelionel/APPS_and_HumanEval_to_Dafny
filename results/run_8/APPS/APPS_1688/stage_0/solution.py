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
        _SRC = "#TO MAKE THE PROGRAM FAST\n\n''' ----------------------------------------------------------------------------------------------------  '''\nimport sys\ninput = sys.stdin.readline\nsys.setrecursionlimit(100000)\nfrom collections import deque\n''' ----------------------------------------------------------------------------------------------------  '''\n\n\n\n\n#FOR TAKING INPUTS\n\n''' ----------------------------------------------------------------------------------------------------  '''\ndef li():return [int(i) for i in input().rstrip('\\n').split(' ')]\ndef val():return int(input().rstrip('\\n'))\ndef st():return input().rstrip('\\n')\ndef sttoli():return [int(i) for i in input().rstrip('\\n')]\n''' ----------------------------------------------------------------------------------------------------  '''\n\n\n\n\n#MAIN PROGRAM\n\n''' ----------------------------------------------------------------------------------------------------  '''\n\nd = deque()\nn = val()\nl = li()\nj = x = 0\ncurrmax = -10000000000000\nans = []\nfor i in range(n):\n    while len(d) and d[0] < i:d.popleft()\n    currmax = l[d[0]%n] if len(d) else l[i]\n    while j<3*n:\n        currmax = max(currmax,l[j%n])\n        while len(d) and l[d[-1]%n] <= l[j%n]:d.pop()\n        d.append(j)\n        if currmax/2 > l[j%n]:\n            ans.append(j-i)\n            break\n        j += 1\n    if j == 3*n:\n        print(*([-1 for _______ in range(n)]))\n        return\nprint(*ans)\n\n\n\n\n\n''' ----------------------------------------------------------------------------------------------------  '''"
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
