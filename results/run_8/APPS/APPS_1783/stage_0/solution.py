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
        _SRC = "line=input().split()\nn=int(line[0])\nk=int(line[1])\nnums=input().split()\nfor i in range(n):\n    nums[i]=int(nums[i])\n\nfirstsum = 0\nfor i in range(k):\n    firstsum+=nums[i]\n\ntotsum=firstsum\nfor i in range(n-k):\n    firstsum-=nums[i]\n    firstsum+=nums[k+i]\n    totsum+=firstsum\nprint(totsum/(n-k+1))\n"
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
