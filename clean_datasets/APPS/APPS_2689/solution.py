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
        _SRC = "# cook your dish here\ns=input()\ni=0 \nl=len(s)\norig=''\nst=[]\nflag=False\nwhile(i<l):\n    if(s[i].isdigit()):\n        num=int(s[i])\n        \n    elif(s[i].isalpha()):\n        if(flag==False):\n            orig+=s[i]\n        else:st.append(s[i]) \n    elif(s[i]=='+'):\n        flag=True\n        st.clear()\n    \n    elif(s[i]=='-'):\n        orig+=(\"\".join(st))*num \n        flag=False\n        \n    i+=1\nif(orig==orig[::-1]):\n    print(\"Return\")\nelse:\n    print(\"Continue\")"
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
