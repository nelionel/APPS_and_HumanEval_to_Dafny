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
        _SRC = "# Enter your code here. Read input from STDIN. Print output to STDOUT\nn=int(input())\nfor i in range(0,n):\n    tmp_str=input()\n    len_tmp_str=len(tmp_str)\n    if(len_tmp_str!=10):\n        ##print \"LENGTH PROBLEM\"\n        print(\"NO\")\n    elif(tmp_str[0]!=\"7\" and tmp_str[0]!=\"8\" and tmp_str[0]!=\"9\"):\n        ##print \"START PROBLEM\"        \n        print(\"NO\")\n    else:\n        check=1\n        for i in tmp_str:\n            if(i>=\"0\" and i<=\"9\"):\n                continue\n            else:\n                check=0\n                break\n        if(check==1):\n            print(\"YES\")\n        else:\n            ##print \"NUMBER PROBLEM\"            \n            print(\"NO\")\n"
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
