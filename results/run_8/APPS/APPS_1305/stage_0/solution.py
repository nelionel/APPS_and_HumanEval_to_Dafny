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
        _SRC = "import sys\nn=int(sys.stdin.readline())\n\nA=list(map(int,sys.stdin.readline().split()))\n\ns=0\nm=0\n\ncase=True\nfor item in A:\n    if(item==50 and s>=1):\n        m+=1\n        s-=1\n        continue\n    if(item==100 and m>=1 and s>=1):\n        m-=1\n        s-=1\n        continue\n    if(item==100 and s>=3):\n        s-=3\n        continue\n    if(item==25):\n        s+=1\n        continue\n    case=False\n    break\n\nif(case):\n    print(\"YES\")\nelse:\n    print(\"NO\")\n"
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
