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
        _SRC = "import operator\nN = eval(input());\nN = int(N);\nk = eval(input());\nk = int(k);\nlist= [];\nfor i in range(k):\n a=eval(input());\n a=int(a);\n list.append(a);\nlist.sort() \nfor i in range(k,N):\n a=eval(input())\n a=int(a)\n if(a>=0):\n  if(a<list[k-1]):\n    list.pop()\n    list.append(a)\n    list.sort()\n else:\n    print(list[k-1]) \n        \n"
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
