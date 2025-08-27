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
        _SRC = "# Enter your code here. Read input from STDIN. Print output to STDOUT\nar=[]\nn=int(input())\nfor i in range(0,n):\n    str_ar=input().strip().split()\n    user_name=str_ar[0]+\" \"+str_ar[1]\n    user_age=int(str_ar[2])\n    user_sex=str_ar[3]\n    user_new_name=\"\"\n    if(user_sex==\"M\"):\n        user_new_name=\"Mr. \"+user_name\n    else:\n        user_new_name=\"Ms. \"+user_name\n    ar.append([user_new_name,user_age])\n\nl = sorted(ar, key=lambda tup: tup[1])\nfor i in range(0,n):\n    print((l[i][0]))\n"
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
