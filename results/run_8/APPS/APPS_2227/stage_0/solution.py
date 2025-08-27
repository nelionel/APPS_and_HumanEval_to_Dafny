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
        _SRC = "s=input()\nans=0\ns=s.replace(\"heavy\",\"1\")\ns=s.replace(\"metal\",\"2\")\nheavy=[]\nmetal=[]\nn=len(s)\nfor i in range(n):\n    if(s[i]==\"1\"):\n        heavy.append(i)\n    elif(s[i]==\"2\"):\n        metal.append(i)\n\nn=len(heavy)\nnn=len(metal)\nx=0\nl=nn\nfor item in heavy:\n    for i in range(x,nn):\n        if(metal[i]>item):\n            ans+=(nn-i)\n            l=i\n            break\n    x=l;\n\nprint(ans)\n"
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
