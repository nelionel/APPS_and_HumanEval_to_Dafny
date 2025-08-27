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
        _SRC = "n = int(input())\na = []\nfor i in range(n):\n    inp = input().split()\n    a.append((int(inp[0]),int(inp[1])))\n#End of Input Part\n\nfirst = []\nsecond = []\nfor i in range(n):\n    first.append(a[i][0])\n    second.append(a[i][1])\n\n# Sort Them\nfirst.sort(reverse = True)\nsecond.sort()\n\nbestAnswer = 0\nfor i in range(n):\n    l = first[0]\n    r = second[0]\n    if(l==a[i][0]):\n        l = first[1]\n    if(r==a[i][1]):\n        r = second[1]\n    curLength = r-l\n    bestAnswer = max(bestAnswer,curLength)\n\n#Print Answer\nprint(bestAnswer)"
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
