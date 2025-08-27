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
        _SRC = "string=input()\nlength=len(string)\ngoodbad=[[1, 0, 0, 0] for x in range(length)]\n\n#good odd\n#bad odd\n#good even\n#bad even\n\nfor i in range(length-1):\n    if string[i]==string[i+1]:\n        goodbad[i+1][0]+=goodbad[i][2]\n        goodbad[i+1][2]+=goodbad[i][0]\n        goodbad[i+1][1]+=goodbad[i][3]\n        goodbad[i+1][3]+=goodbad[i][1]\n    else:\n        goodbad[i+1][3]+=goodbad[i][0]\n        goodbad[i+1][0]+=goodbad[i][3]\n        goodbad[i+1][1]+=goodbad[i][2]\n        goodbad[i+1][2]+=goodbad[i][1]\n\noddct=0\nevenct=0\nfor i in range(len(goodbad)):\n    oddct+=goodbad[i][0]\n    evenct+=goodbad[i][2]\nprint(evenct, oddct)\n"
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
